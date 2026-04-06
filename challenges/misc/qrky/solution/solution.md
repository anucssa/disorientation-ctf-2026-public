# Solution

This is easy to solve once you know how to read a QR code by hand :)

Two easy things immediately are the two alignment patterns. The encoding type and length are not obscured (only part of `disorientation{` is), so you can either manually encode that bit and scan, or just read the rest out as bytes.

For convenience, the original qr is below

![original-qr.png](original-qr.png)