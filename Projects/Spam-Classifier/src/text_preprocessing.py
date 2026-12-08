import re
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

ps = PorterStemmer()

try:
  stop_words = set(stopwords.words('english'))
except LookupError:
  if not nltk.download('stopwords', quiet=True):
    raise RuntimeError("Unable to download the NLTK stopwords corpus.")
  stop_words = set(stopwords.words('english'))
punct_set = set(string.punctuation)
stem_cache = {}

def fast_stem(word):
  stemmed = stem_cache.get(word)
  if stemmed is None:
    stemmed = ps.stem(word)
    stem_cache[word] = stemmed
  return stemmed


def transform_text(text):
  if not isinstance(text, str):
    return ''

  # Lowercase and extract alphanumeric tokens quickly
  tokens = re.findall(r'[a-z0-9]+', text.lower())

  # Filter stopwords & punctuation, then stem in a single pass
  processed = [
      fast_stem(token)
      for token in tokens
      if token not in stop_words and token not in punct_set
  ]

  return ' '.join(processed)