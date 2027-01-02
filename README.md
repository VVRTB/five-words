# Five Words

A phone app that teaches five advanced English words a day. Each word has a picture, audio, meaning, example sentences and a memory trick, plus Spanish and Hindi on tap. A recap quiz comes every three days and a test every week.

No account is needed: progress stays on each learner's own device. It is a static site served by GitHub Pages and works offline after the first visit.

## Adding words

Words are in `content/words*.txt`, one per line, with 18 fields separated by `|`. Add new words in a new file, in multiples of five, and never reorder or remove existing ones, because each day is five words by position. Then rebuild:

    python3 content/build.py content/words1.txt content/words2.txt content/words3.txt content/words4.txt words.json
