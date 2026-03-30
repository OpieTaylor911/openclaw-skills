#!/usr/bin/env python3
"""
ShopGoodwill search script.
Usage: python3 goodwill_search.py "search query" [--max 20] [--min-price 0] [--max-price 999999] [--laptops-only]
"""

import sys
import json
import argparse
import requests
from datetime import datetime, timezone

API_ROOT = "https://buyerapi.shopgoodwill.com/api"
IMAGE_BASE = "https://shopgoodwillimages.azureedge.net/production/"

SKIP_KEYWORDS = ['dock', 'docking', 'battery', 'adapter', 'charger', 'cable',
                  'sleeve', 'stand', 'lot of', 'chargers', 'power supply']


def build_session():
    s = requests.Session()
    s.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 6.1; WOW64; rv:12.0) Gecko/20100101 Firefox/12.0',
        'Accept': 'application/json, text/plain, */*',
        'Content-Type': 'application/json',
        'Origin': 'https://shopgoodwill.com',
        'Referer': 'https://shopgoodwill.com/',
    })
    return s


def search(query, max_results=20, low_price=0, high_price=999999, accessories=True):
    session = build_session()
    payload = {
        'isSize': False, 'isWeddingCatagory': 'false', 'isMultipleCategoryIds': False,
        'isFromHeaderMenuTab': False, 'layout': '', 'searchText': query,
        'selectedGroup': '', 'selectedCategoryIds': '', 'selectedSellerIds': '',
        'lowPrice': str(low_price), 'highPrice': str(high_price),
        'searchBuyNowOnly': '', 'searchPickupOnly': 'false', 'searchNoPickupOnly': 'false',
        'searchOneCentShippingOnly': 'false', 'searchDescriptions': 'true',
        'searchClosedAuctions': 'false', 'closedAuctionEndingDate': '',
        'closedAuctionDaysBack': '7', 'searchCanadaShipping': 'false',
        'searchInternationalShippingOnly': 'false', 'sortColumn': '1',
        'sortDescending': 'false', 'savedSearchId': 0, 'useBuyerPrefs': 'true',
        'searchUSOnlyShipping': 'false', 'categoryLevelNo': '1', 'categoryLevel': 1,
        'categoryId': 0, 'partNumber': '', 'catIds': '',
        'page': 1, 'pageSize': 40
    }

    all_items = []
    page = 1
    total = None

    while len(all_items) < max_results:
        payload['page'] = page
        try:
            res = session.post(f"{API_ROOT}/Search/ItemListing", json=payload, timeout=15)
            res.raise_for_status()
            data = res.json()
        except Exception as e:
            print(f"ERROR: {e}", file=sys.stderr)
            break

        sr = data.get('searchResults', {})
        items = sr.get('items', [])
        if total is None:
            total = sr.get('itemCount', 0)

        if not items:
            break

        all_items.extend(items)
        if len(items) < 40 or len(all_items) >= total:
            break
        page += 1

    # Optionally filter out accessories
    if not accessories:
        all_items = [i for i in all_items
                     if not any(k in i.get('title', '').lower() for k in SKIP_KEYWORDS)]

    return all_items[:max_results], total


def fmt_end_time(ts):
    try:
        dt = datetime.fromisoformat(ts)
        # shopgoodwill times are in Pacific time (naive)
        return dt.strftime('%m/%d %I:%M %p PT')
    except Exception:
        return ts


def fix_image_url(raw_url):
    """Fix backslash path separators in image URLs."""
    if not raw_url:
        return None
    return raw_url.replace('\\', '/')


def main():
    parser = argparse.ArgumentParser(description='Search ShopGoodwill')
    parser.add_argument('query', help='Search query')
    parser.add_argument('--max', type=int, default=20, help='Max results (default 20)')
    parser.add_argument('--min-price', type=float, default=0, help='Minimum price filter')
    parser.add_argument('--max-price', type=float, default=999999, help='Maximum price filter')
    parser.add_argument('--no-accessories', action='store_true',
                        help='Filter out common accessories (docks, cables, etc.)')
    parser.add_argument('--json', action='store_true', dest='json_out',
                        help='Output raw JSON')
    args = parser.parse_args()

    items, total = search(
        args.query,
        max_results=args.max,
        low_price=args.min_price,
        high_price=args.max_price,
        accessories=not args.no_accessories
    )

    if args.json_out:
        print(json.dumps({'total': total, 'returned': len(items), 'items': items}, indent=2))
        return

    print(f"ShopGoodwill search: \"{args.query}\"")
    print(f"Total results on site: {total} | Showing: {len(items)}")
    print("=" * 70)

    for item in items:
        item_id = item.get('itemId')
        title = item.get('title', 'N/A')
        price = item.get('currentPrice', 0)
        bids = item.get('numBids', 0)
        ends = fmt_end_time(item.get('endTime', ''))
        remaining = item.get('remainingTime', '')
        image = fix_image_url(item.get('imageURL', ''))
        url = f"https://shopgoodwill.com/item/{item_id}"

        print(f"\n[{item_id}] {title}")
        print(f"  💰 ${price:.2f}  |  🔨 {bids} bids  |  ⏰ {ends} ({remaining.strip()})")
        print(f"  🔗 {url}")
        if image:
            print(f"  🖼  {image}")

    print()


if __name__ == '__main__':
    main()
