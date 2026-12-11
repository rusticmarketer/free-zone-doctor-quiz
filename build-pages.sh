#!/bin/sh
# Regenerates qualified/ and not-qualified/ from index.html. Run after every change to index.html.
set -e
cd "$(dirname "$0")"
for page in qualified not-qualified; do
  mkdir -p "$page"
  sed -e 's#<meta name="fzd-page" content="quiz">#<meta name="fzd-page" content="'"$page"'">\n<base href="../">#' \
      -e 's#<title>Free Zone Doctor diagnosis</title>#<title>Free Zone Doctor diagnosis: '"$page"'</title>#' \
      index.html > "$page/index.html"
done
