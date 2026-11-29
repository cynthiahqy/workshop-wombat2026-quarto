#!/bin/sh
# Rebuild exercises.zip (served on the site) from exercises/ and starter-kit/, without rendered output.
cd "$(dirname "$0")"
rm -f exercises.zip
zip -qr exercises.zip exercises starter-kit \
  -x '*/_site/*' '*_files/*' '*.html' '*/.quarto/*' '*.DS_Store' '*/_freeze/*'
echo "exercises.zip: $(unzip -l exercises.zip | tail -1)"
