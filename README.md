# Drone from scratch

I’m Charchit, an electrical and computer engineering student at Calvin University. I started this project because I wanted to understand what happens between a signal on my oscilloscope and a motor actually spinning.

My first question came from a bench test. The motor started turning when the function generator showed about **23% duty cycle**. If I changed the frequency, would 23% still mean the same thing?

[Read my bench notes](BENCH.md) · [Explore the math](PWM.md) · [Log a measurement](LOG.md)

## Where I am

I’ve seen the motor spin clockwise on the bench. I haven’t documented a complete flight here. I’m keeping the observations separate from the things I still need to verify.

## Try the calculation

With Python 3 installed, run this from the project folder.

```sh
python3 pwm.py 100 23
```

This example prints a 10 ms period and a 2300 µs high time. The frequency is an example. I didn’t record it in my original notes. The script only does math and doesn’t connect to any hardware.

## What I want to add next

- A labeled scope screenshot with the frequency and high time visible.
- A comparison between the measured high time and the Python calculation.
- A sketch showing which parts carry power and which carry control signals.

If you spot a mistake, open an issue with the line you’re questioning and how you’d check it. I’d especially appreciate examples of how other students document scope measurements.

[MIT license](LICENSE)
