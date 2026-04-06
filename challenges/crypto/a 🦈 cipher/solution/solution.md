# Solution

cipher: 🥻🦏🦌🥇🦏🦜🦔🦉🦓🦌🥇🦎🦈🦛🦌🦒🦌🦌🦗🦌🦙🦚🥇🦖🦍🥇🦛🦏🦌🥇🦚🦌🦈🦚🥓🥇🦚🦈🦍🦌🦎🦜🦈🦙🦋🦐🦕🦎🥇🦛🦏🦌🥇🦉🦙🦐🦋🦎🦌🦚🥇🦛🦖🥇🦛🦏🦌🥇🦋🦌🦗🦛🦏🦚🥇🦖🦍🥇🦛🦏🦌🥇🦜🦕🦒🦕🦖🦞🦕🥕🥇🦋🦐🦚🦖🦙🦐🦌🦕🦛🦈🦛🦐🦖🦕🦢🦚🦌🦈🦍🦓🦖🦖🦙🦆🦊🦈🦉🦓🦌🦚🦆🦉🦌🦞🦈🦙🦌🦤

One way to solve this is by looking out for common words e.g. 'the' and slowly making character-emoji substitutions. We explore a different method:

Observe that many of the emojis in the above cipher sit in the same area of the Unicode table. It can also be inferred that the medal emoji "🥇" maps to the regular space character " ":
* it seems to split the text into word-length sections
* the last 30-ish characters don't have any 🥇's; this is likely where the flag is

Using some Python, we apply a rotation to each character using the " " -> "🥇" map as a reference:

```python
>>> [chr(ord(x) - (ord("🥇") - ord(" "))) for x in a]
['T', 'h', 'e', ' ', 'h', 'u', 'm', 'b', 'l', 'e', ' ', 'g', 'a', 't', 'e', 'k', 'e', 'e', 'p', 'e', 'r', 's', ' ', 'o', 'f', ' ', 't', 'h', 'e', ' ', 's', 'e', 'a', 's', ',', ' ', 's', 'a', 'f', 'e', 'g', 'u', 'a', 'r', 'd', 'i', 'n', 'g', ' ', 't', 'h', 'e', ' ', 'b', 'r', 'i', 'd', 'g', 'e', 's', ' ', 't', 'o', ' ', 't', 'h', 'e', ' ', 'd', 'e', 'p', 't', 'h', 's', ' ', 'o', 'f', ' ', 't', 'h', 'e', ' ', 'u', 'n', 'k', 'n', 'o', 'w', 'n', '.', ' ', 'd', 'i', 's', 'o', 'r', 'i', 'e', 'n', 't', 'a', 't', 'i', 'o', 'n', '{', 's', 'e', 'a', 'f', 'l', 'o', 'o', 'r', '_', 'c', 'a', 'b', 'l', 'e', 's', '_', 'b', 'e', 'w', 'a', 'r', 'e', '}']
```