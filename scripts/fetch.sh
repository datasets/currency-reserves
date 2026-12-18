#!/bin/sh
# Download the IMF COFER (Currency Composition of Official Foreign Exchange Reserves) dataset into archive/.
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
curl -fsSL -A "$ua" -H 'Accept: application/vnd.sdmx.data+csv;version=1.0.0' \
  'https://api.imf.org/external/sdmx/2.1/data/COFER/all?startPeriod=1999&detail=dataonly' -o archive/cofer.csv
