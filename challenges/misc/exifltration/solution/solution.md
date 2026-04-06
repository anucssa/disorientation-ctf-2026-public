# Solution

There's an extra exif tag at `0x1234` in this image with the string.

The challenge description hints at a tool for reading the metadata (`exiftool` should not be too hard to find because "EXIF" in the challenge name is capitalised).
Using `exiftool -v 0x1234.jpg` shows a tree view of exif sections. The `EXIF_0x1234` section has text. You can also see it belongs to `ExifIFD`.

Using `exiftool -b -u -ExifIFD:Exif_0x1234 0x1234.jpg` gives us the string below.
```
Zoowee is at his disorientation{und3rw0t3r_la1r, LOC}! I have set LOC=State in this jpg.
```


the state in the exif data is `WA`, so the flag is
`disorientation{und3rw0t3r_la1r, WA}`

## Alternative Solution
You can directly open the image using a hex editor and read off the flag and state as well if you don't use `exiftool`.