#!/usr/bin/env python3
"""Read scan timestamps from GEO CEL headers listed in a sample SOFT file."""
import argparse
import csv
import gzip
import hashlib
import re
import sys
from pathlib import Path
from urllib.request import urlopen

KEY = 'affymetrix-scan-date'.encode('utf-16-be')


def scan_date(header):
    if header.count(KEY) != 1:
        raise ValueError('Expected exactly one scan-date field')
    offset = header.index(KEY) + len(KEY)
    length = int.from_bytes(header[offset:offset + 4], 'big')
    if length != 40:
        raise ValueError('Unexpected scan-date field length')
    text = header[offset + 4:offset + 4 + length].decode('utf-16-be')
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z', text):
        raise ValueError('Unexpected scan-date format')
    return text


def cel_urls(path):
    sample = None
    with path.open(encoding='utf-8') as file:
        for line in file:
            if line.startswith('^SAMPLE = '):
                sample = line.strip().split(' = ', 1)[1]
            elif line.startswith('!Sample_supplementary_file = ') and '.CEL.gz' in line:
                url = line.strip().split(' = ', 1)[1]
                prefix = 'ftp://ftp.ncbi.nlm.nih.gov/'
                if not sample or not url.startswith(prefix):
                    raise ValueError('Unexpected GEO sample URL')
                yield sample, 'https://ftp.ncbi.nlm.nih.gov/' + url[len(prefix):]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('soft', type=Path)
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['sample', 'url', 'scan_date', 'header_sha256'])
    for sample, url in cel_urls(args.soft):
        with urlopen(url, timeout=30) as response, gzip.GzipFile(fileobj=response) as cel:
            header = cel.read(32768)
        writer.writerow([sample, url, scan_date(header), hashlib.sha256(header).hexdigest()])


if __name__ == '__main__':
    main()
