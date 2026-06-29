#!/usr/bin/env python3
"""BrowsePilot Agent CLI — run predefined browser automation tasks."""

import argparse
import asyncio
import sys

from tasks import amazon_browse, google_search


def main() -> None:
	parser = argparse.ArgumentParser(
		description='BrowsePilot Agent — run predefined browser automation tasks.',
	)
	parser.add_argument(
		'task',
		choices=['google', 'amazon'],
		help='Task to run: google (search demo) or amazon (browse demo)',
	)
	parser.add_argument(
		'--headed',
		action='store_true',
		help='Show the browser window (default: headless)',
	)
	args = parser.parse_args()
	headless = not args.headed

	if args.task == 'google':
		asyncio.run(google_search.run(headless=headless))
	elif args.task == 'amazon':
		asyncio.run(amazon_browse.run(headless=headless))
	else:
		parser.print_help()
		sys.exit(1)


if __name__ == '__main__':
	main()
