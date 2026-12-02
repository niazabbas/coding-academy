# Teacher Course Map

This teacher map supports New World Coding Academy's Python Art Lessons course. It organizes the lesson scripts into a suggested sequence of 21 class sessions. The session numbers show the teaching order, not a deadline or a promise that every lesson will fit in one class. The lesson plans aim for 45-60 minutes, but actual pacing depends on students' experience, setup time, questions, and how much they choose to customize.

Website: [tothenewworld.com](https://tothenewworld.com/)

Questions? [Contact New World Coding Academy](https://tothenewworld.com/about/).
For program details, visit [our Programs page](https://tothenewworld.com/programs/).

## Age and Level Guide

- **Level 1: Starter, suggested ages 9+**. No prior Python experience is needed, but students should be ready to type short commands and follow written steps. Scratch experience can help; an 8-year-old may enjoy these lessons with support.
- **Level 2: Builder, suggested ages 10+**. Students have tried basic text-based Python and are ready to use functions, loops, lists, and simple decisions.
- **Level 3: Challenge, suggested ages 11+**. Students combine several ideas in interactive programs. The recursion lesson is an optional stretch for many learners.

The age ranges overlap and are recommendations, not requirements. Use confidence, reading level, typing comfort, prior coding experience, and interest to decide where each student should begin. Students do not need to be a certain age to try a level. For many 8-year-olds, Scratch is a more accessible first experience before moving to text-based Python.

## Pacing

For a group of about eight students, we will use one session per lesson as a starting estimate. We expect many Starter lessons to fit in one 45-60 minute class when students follow the prepared script and make a small change. We may spend more than one class on Builder and Challenge lessons, especially when students are learning several new ideas, debugging, or creating their own extensions. When needed, we will continue a lesson in the next class; understanding and exploration matter more than keeping to the session numbers.

## Suggested Sequence

| Session | Level | Lesson | Main ideas | Teaching focus |
|---:|---|---|---|---|
| 1 | Starter | [First Turtle Drawing](../lessons/Level-1-Starter/1.1_turtle-first-drawing.py) | Commands, variables, colors, movement | Follow commands in order; change size and color values. |
| 2 | Starter | [Traffic Light](../lessons/Level-1-Starter/1.2_turtle-traffic-light.py) | Coordinates, variables, circles | Explore how x/y positions move objects and how size changes a drawing. |
| 3 | Starter | [Rocket](../lessons/Level-1-Starter/1.3_turtle-rocket.py) | Shape sequence, pen up/down, coordinates | Combine simple shapes into one picture. |
| 4 | Starter | [Treasure Map](../lessons/Level-1-Starter/1.4_turtle-treasure-map.py) | Coordinates, paths, pen control | Plan a route and move the treasure by changing coordinates. |
| 5 | Starter | [Name Art](../lessons/Level-1-Starter/1.5_turtle-name-art.py) | Text and number variables, color | Personalize text, position, and underline. |
| 6 | Starter | [Shape Sampler](../lessons/Level-1-Starter/1.6_turtle-shape-sampler.py) | Angles, sizes, coordinates | Compare turns for squares and triangles, and draw a circle. |
| 7 | Builder | [House](../lessons/Level-2-Builder/2.1_turtle-house.py) | Functions, parameters, `for` loops | Treat drawing functions as reusable blocks with inputs. |
| 8 | Builder | [Spiral Circle](../lessons/Level-2-Builder/2.2_turtle-spiral-circle.py) | Loops, turns, random choices | Change loop count and angle to remix a repeated pattern. |
| 9 | Builder | [Stars](../lessons/Level-2-Builder/2.3_turtle-stars.py) | Functions, variables, randomness, loops | Trace how each repeated star gets its own color, size, and position. |
| 10 | Builder | [Turtle Race](../lessons/Level-2-Builder/2.4_turtle-race.py) | Random numbers, loops, conditions, stopping | Follow one race turn and identify how the finish condition stops the race. |
| 11 | Builder | [Green Turtle Race](../lessons/Level-2-Builder/2.5_turtle-racing-green.py) | Lists, `for` and `while` loops, conditions | Match racer colors to start positions; add a racer carefully. |
| 12 | Builder | [Spiral Square](../lessons/Level-2-Builder/2.6_turtle-spiral-square.py) | Lists, list positions, `%`, loops | Trace how `%` cycles through a list of colors. |
| 13 | Builder | [Shape Remix](../lessons/Level-2-Builder/2.7_turtle-shape-remix.py) | Functions, parameters, lists, changing variables | Combine a color list, a drawing function, and a loop to make a pattern. |
| 14 | Challenge | [Turtle Sketch](../lessons/Level-3-Challenge/3.1_turtle-sketch.py) | Keyboard events, functions | Connect keys to movement blocks and test the controls. |
| 15 | Challenge | [Shape Buttons](../lessons/Level-3-Challenge/3.2_buttons.py) | Mouse events, coordinates, `if`/`elif` | Map click positions to button areas and actions. |
| 16 | Challenge | [Turtle Stamp](../lessons/Level-3-Challenge/3.3_turtle-stamp.py) | Mouse clicks, lists, randomness | Combine click coordinates with random stamp choices. |
| 17 | Challenge | [Catch the Star](../lessons/Level-3-Challenge/3.4_turtle-catch-star.py) | Keyboard events, distance, conditions, score | Trace a key press through movement to the catch check and score update. |
| 18 | Challenge | [Race Loop](../lessons/Level-3-Challenge/3.5_turtle-race-loop.py) | Timers, game state, restart events | Step through one timed move and explain why the screen needs time between moves. |
| 19 | Challenge | [Turtle Tree](../lessons/Level-3-Challenge/3.6_turtle-tree.py) | Recursion, conditions, stopping rules | Trace the two smaller branches; teach as an optional stretch if needed. |
| 20 | Challenge | [Mouse Mission](../lessons/Level-3-Challenge/3.7_mouse-mission.py) | Mouse aiming, click events, scores, turns | Let partners take equal turns and compare their results. |
| 21 | Challenge | [Tic-Tac-Toe](../lessons/Level-3-Challenge/3.8_turtle-tic-tac-toe.py) | Mouse clicks, 2D lists, conditions, win checking | Follow a click into a row/column and discuss how a winning line is found. |

## A Simple Lesson Rhythm

1. **Predict:** We ask students what they think a command or changed value will do.
2. **Run:** We let students observe the result before explaining every detail.
3. **Explore:** We have students change one value at a time and compare outcomes.
4. **Create:** We invite students to remix a block, picture, or game rule.
5. **Explain:** We ask students to describe what changed and why.

## Preparation Notes

- Before class, we run each script in the same editor and computer setup students will use. Turtle support varies, especially in browser-based and Raspberry editors.
- For mouse and keyboard lessons, we check that the editor passes those events to the Turtle window.
- For recursion and timer-driven animation, we introduce the ideas in small steps and let students explore the visible behavior before studying every implementation detail.
- The scripts include lesson-specific teacher notes. We use this map as the overview and consult the notes in each script when planning a session.
