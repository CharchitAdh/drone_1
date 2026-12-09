# Bench journal

## What I had on hand

| Part | What I know |
| --- | --- |
| Motor | Brushless outrunner, exact model still to be recorded |
| Electronic speed controller (ESC) | HobbyKing 20 A |
| Battery | 3S LiPo, 11.1 V nominal, 4000 mAh |
| Receiver | Turnigy 2.4 GHz |
| Original flight controller | Hextronik KK2 |
| Lab equipment | Function generator, oscilloscope and bench supply |

This is an inventory. I didn’t record which power source I used for each test.

## First motor test

I saw the motor start turning around 23% duty cycle. I also observed clockwise rotation. I didn’t write down the viewing direction, so I’ll include that next time.

The biggest gap in my notes is the signal frequency. Without it, I can’t convert that percentage into a unique pulse width. I also can’t say that 23% means 23% motor speed.

## What went wrong with my first controller

I connected the battery with the polarity reversed and damaged my KK2. I later bought a replacement. I want my next wiring sketch to show positive and negative at each connector so I can check the connections before powering anything.

## What would make this useful to someone else?

A scope capture alongside the settings would let someone check my math. I’ll use the [measurement log](LOG.md) for that. The 23% observation is specific to my test and shouldn’t be used as a setup instruction.
