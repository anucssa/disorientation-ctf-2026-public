# Solution
Starting from `lastlandmark.jpg` we can guess that it is a wreck of some kind.
Doing google image search will come up with a few results but nothing will match
because the underwater photo was taken in bad visibility conditions and
at a very weird angle. Its quailty was also lowered using ffmpeg.

Searching combined with the term `WA` or `Australia`
(as suggested from the predecessor challenge `EXIFltration`), you could get
very lucky and find out it's the Rockingham wreck trail. If not, there are more
hints available.


By using the same decoding trick from EXIFltration we can read this message from
the wreck image
`exiftool -b -ExifIFD:Exif_0x1234 -u lastlandmark.jpg`:
```
I measured depth=17 metres here, lost track of Zoowee Blubberworth. He must be off the ropes!
```
"depth=17 metres" and "off the ropes" suggest that the wreck is at 17 metres deep
and there were navigational ropes available in the area (suggesting its a trail/well known location and
not a random spot). 

The rope hint is expected to be hard to get but even if you search google
for "WA 17 metre deep wreck", Rockingham dive trail comes up anyway and its one
of the only places in WA with a wreck at 17 metres.

## After confirming its the Rockingham dive trail


Using the exif data from the ball image gives us

`exiftool -b -ExifIFD:Exif_0x1234 -u "The ball.jpg`:
```
How did Zoowee even find a parking spot here so close to the ball?? oh wait is that the ZooweeZoomer™ on top of the keep clear area?
```
So there is a parking area next to the ball and its also close to the trail.
There's also a google maps marker directly on the ball that says "Floating Stone Ball".

Use google maps to get the longitude and latitude of the ball and get the flag.

Walk around the area close to the dive trail using google street view
and noticing the parking lot with the keep clear area is also possible.

For reference the longitude and latitude is -32.27379363324681, 115.73112973857556

and the flag is
`disorientation{-32.27379363324681, 115.73112973857556}`
(directly copied from google maps).