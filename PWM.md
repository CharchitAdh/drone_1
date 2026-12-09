# What does 23% mean?

Imagine a repeating signal that stays high for part of each cycle. Duty cycle tells me what fraction of that cycle is high. Pulse width tells me how long it stays high.

- Period in seconds = 1 / frequency in Hz
- High time in seconds = period × duty cycle in percent / 100

| Example frequency | Period | Duty cycle | High time |
| --- | --- | --- | --- |
| 100 Hz | 10 ms | 23% | 2.30 ms |
| 200 Hz | 5 ms | 23% | 1.15 ms |

Double the frequency and the same percentage gives half the high time. These are arithmetic examples only. They aren’t settings for my ESC.

## Check yourself

A scope shows a 4 ms period and a 1 ms high time. What’s the duty cycle?

<details>
<summary>Show answer</summary>

1 ms / 4 ms × 100 = 25%. The frequency is 1 / 0.004 s = 250 Hz.

</details>
