# My view on clean code: *Write to Understand, Test to Trust.*

<!--
The template for your report in Assignment 3: copy it to report.md in the root of your repo and write there, never
in this file. Keep the headings. Replace each comment with your text.

You write the report as you go: most exercises end with a step "Your findings on ..." that tells you which chapter
to add a few lines to. Bullets are fine while you work; rewrite them into prose before you hand in.

Every claim about your own work needs evidence that only you have: a commit (its SHA, linked), a line of code, a
number you measured, a mistake you made. A general definition without an example of your own does not count.

doc/writing-the-report.md explains what each part should contain, and how it is graded.
-->

- **Name:** Chrispine Ochieng Otiato
- **Email:** iamchris.otiato@gmail.com
- **Education program:** Bachelor Programme in Software Development, 180 credits (TBSE3)
- **Group in Assignment 2:** Group 15, [tdd-assignment-2](https://github.com/Jardimjose/tdd-assignment-2)
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1

Clean code is code that is easy to read, understand, test and maintain. I find code with meaningful variable, method and class names easy to read, follows a consistent structure and avoids unnecessary complexity and repetition. Methods used should be small, focused and responsible for performing specific tasks.

When it comes to testability, clean code should test and debugg easier because individual components should be tested independently and when changes are required, they should be easily identified without affecting other parts of the program.

In general, clean code is not just about writing code that works, but writing code that is simple, reliable, efficient and understandable to both the original owner and other developers who may work with it in the future.

## 2 The project and its tools

### What I did

The project gave me an opportunity to work with several development tools, most of which were new to me.

- **Setup:** Setting up the project took some time, but it helped me understand the importance of dependency management, code quality, testing and maintaining a consistent development environment.

- **uv:** This was a useful tool for installing and managing project dependencies. I learned how it simplifies the setup process and ensures that the correct versions of libraries are installed.

- **poe:** This tool was new to me, and it took some time to understand how it works and how it helps automate development tasks.

- **Ruff:** I learned how Ruff helps identify code errors, unused imports and formatting issues, making the code cleaner and more consistent.

- **pytest:** I learned how pytest automatically discovers the tests we write and allows different parts of the program to be tested independently.

- **Coverage:** I liked how this tool identifies lines of code that have not yet been covered by tests. It provides useful guidance on areas that require further testing.

- **Textual:** I gained an understanding of how Python can be used to develop interactive terminal user interfaces (TUIs).

- **iCloud and virtual environment:** One challenge I experienced was related to iCloud synchronization on my MacBook, which interfered with the project environment. Using `.venv` helped isolate the project's dependencies, while the `chflags` command helped address file-related issues. This taught me more about virtual environments, file flags and troubleshooting through the terminal.

### An open question

Although I have gained some experience with pytest, I am still learning how to identify all the behaviours that need to be tested. How can a developer determine whether enough tests have been written to ensure that a program works correctly?

### What I think now

Overall, I believe that most of these tools would be useful in future projects. They simplify development, improve code quality and make software easier to test and maintain. I would also like to explore the Textual library further by developing my own interactive terminal user interface.

## 3 Unit tests

### What I did 

I started by creating a test checklist that identified the different behaviours of the Pig game that needed to be tested. These included game initialisation, rolling the die, holding, taking turns, winning the game and handling invalid inputs.

During the testing process, I used the following techniques:

- **Arrange-Act-Assert (AAA):** I organised my tests into three stages: preparing the required conditions, executing the method being tested and verifying the expected result.

- **Fixtures:** I used the `game` fixture to provide a new game for each test. This reduced unnecessary repetition and ensured that the tests could be executed independently.

- **FakeDie:** I used predetermined dice values instead of random values. This made the tests predictable and allowed me to control the conditions being tested.

- **Parametrization:** I used `@pytest.mark.parametrize` to test multiple values without writing separate methods for each value. Examples included rolling values from 2 to 6 and testing games with 2, 3 and 4 players.

- **Exception testing:** I used `pytest.raises` to verify that the program correctly rejects invalid inputs and operations, such as duplicate player names, invalid winning goals and rolling or holding after the game is over.

- **Code coverage:** I achieved 100% code coverage in`src/pig/game.py`, covering 41 statements and 12 branches.

#### Discovery of a bug

One interesting discovery during the testing process was that the program still contained a bug despite achieving 100% code coverage. When a player's score was exactly equal to the winning goal, the program did not declare the player as the winner.

The problem was caused by the following condition in the `hold()` method:

```python
if self.scores[self.player] > self.goal:
```

The test expected "Ada" to be the winner but received `None`. This happened because the condition only recognised scores that were greater than the winning goal.

I corrected the condition by changing the comparison operator from `>` to `>=`:

```python
if self.scores[self.player] >= self.goal:
```

After correcting the condition and removing the expected failure marker, the test passed. This helped me understand the importance of testing boundary conditions.

#### Relevant Git commits

The following commits demonstrate some of the important stages of my unit testing process:

- **Test checklist:** [24b5c0c](https://github.com/chris-otiato/TDD-Exercise/commit/24b5c0c)
  — Creating the test checklist and writing the initial tests.

- **FakeDie:** [782129f](https://github.com/chris-otiato/TDD-Exercise/commit/782129f)
  — Implementing FakeDie to make the tests predictable.

- **Parametrization:** [846b199](https://github.com/chris-otiato/TDD-Exercise/commit/846b199)
  — Testing dice values from 2 to 6.

- **Taking turns:** [fdb903c](https://github.com/chris-otiato/TDD-Exercise/commit/fdb903c)
  — Testing turn rotation in games with 2, 3 and 4 players.

- **Exception testing:** [5282eab](https://github.com/chris-otiato/TDD-Exercise/commit/5282eab)
  — Verifying that duplicate player names raise a ValueError.

- **Red phase:** [b9ac6f8](https://github.com/chris-otiato/TDD-Exercise/commit/b9ac6f8)
  — Writing a failing test that exposed the boundary-condition bug.

- **Green phase:** [8f617f6](https://github.com/chris-otiato/TDD-Exercise/commit/8f617f6)
  — Correcting the comparison operator and making the test pass.

### An open question

If a program can achieve 100% code coverage and still contain bugs, how can a developer identify missing boundary cases and determine whether the tests are sufficient to verify the program's correctness?

### What I think now

Before this exercise, I did not fully understand the difference between achieving high code coverage and having effective tests.
I now understand that code coverage shows which parts of the program have been executed during testing, but it does not guarantee that the program behaves correctly in every situation.

I also learned that writing small tests that focus on individual behaviours makes it easier to identify problems and understand why a test fails. Using fixtures, FakeDie and parametrization made the tests more consistent, readable and easier to maintain.

In future projects, I would create a test checklist before writing tests and pay more attention to boundary conditions rather than relying only on coverage percentages. I believe that effective unit testing contributes to sustainable programming by making
software more reliable, maintainable and easier to modify.

## 4 TDD

### What I did

In this exercise, I implemented a computer player for the Pig game using Test-Driven Development (TDD). The implementation consisted of the `HoldAt` strategy, which determines whether the computer should continue rolling or hold, and the `play_turn()` function, which controls how the computer plays its turn.

Before starting the implementation, I moved `FakeDie` to `tests/pig/conftest.py` so that it could be reused by different
test modules without duplicating code ([1013d56](https://github.com/chris-otiato/TDD-Exercise/commit/1013d56)).

I followed a checklist of 12 tests and worked through them individually using the Red-Green-Refactor cycle.

- **Red:** I wrote a test before implementing the required functionality. I used `@pytest.mark.xfail(strict=True)` to
  mark known failures.

- **Green:** I implemented the minimum amount of code required to make the test pass and removed the `xfail` marker.

- **Refactor:** After the tests passed, I improved the structure, readability and maintainability of the code without changing
  its behaviour.

During the exercise, I completed seven Red-Green pairs. One example was the Red commit
[ffecbb5](https://github.com/chris-otiato/TDD-Exercise/commit/ffecbb5), followed by the Green commit
[2d36102](https://github.com/chris-otiato/TDD-Exercise/commit/2d36102), where I initially used `return True` as the simplest implementation required to satisfy the test.

Some tests, specifically items 3, 5, 7, 11 and 12, passed immediately because the required behaviour had already been implemented by previous steps. For items 3, 5, 7 and 11, I temporarily modified the relevant code to verify that these tests could detect incorrect behaviour before restoring the correct implementation.

I also performed three refactoring activities:

- Improving the readability of the conditions that determine when the computer player should hold ([aa832d3](https://github.com/chris-otiato/TDD-Exercise/commit/aa832d3)).

- Combining related turn total tests into a parametrized test to reduce repetition ([19d92f0](https://github.com/chris-otiato/TDD-Exercise/commit/19d92f0)).

- Adding type hints and docstrings to improve code readability and documentation ([708d364](https://github.com/chris-otiato/TDD-Exercise/commit/708d364)).

#### Tournament experiment

After completing the tests and implementing the computer player, I created a tournament
([3d6a4ae](https://github.com/chris-otiato/TDD-Exercise/commit/3d6a4ae)) to compare different `HoldAt` strategies.

The purpose of the experiment was to investigate how different holding limits influence the performance of computer players.
I conducted five tournament runs, each consisting of 1,000 games.

| Run | Strategy 1 | Wins | Strategy 2 | Wins | Winner |
|----:|------------|-----:|------------|-----:|--------|
| 1   | HoldAt(20) | 510  | HoldAt(25) | 490  | 20     |
| 2   | HoldAt(10) | 334  | HoldAt(15) | 666  | 15     |
| 3   | HoldAt(5)  | 87   | HoldAt(10) | 913  | 10     |
| 4   | HoldAt(20) | 474  | HoldAt(25) | 526  | 25     |
| 5   | HoldAt(25) | 558  | HoldAt(30) | 442  | 25     |

A total of 5,000 games were played during the experiment.

The results showed that a very low holding limit, such as 5, performed poorly against a limit of 10. However, the comparison
between limits 20 and 25 produced relatively close results.

Across the two runs comparing these strategies, `HoldAt(20)` won 984 games (49.2%), while `HoldAt(25)` won 1,016 games (50.8%).

Although `HoldAt(25)` performed slightly better in this comparison, the small difference and the randomness of the dice make it
difficult to conclude that it is always the better strategy. More experiments would be required to determine which strategy
performs best.

### An open question

During the exercise, I noticed that some tests passed immediately because their required functionality had already been implemented through earlier tests.

This made me wonder whether changing the order of the test checklist would influence the design of the program. Would a
different testing order lead to a different implementation, even if the final requirements remained the same?

### What I think now

Before this exercise, I was more familiar with writing tests after implementing the code. Writing the tests first was initially
challenging because it required me to understand the expected behaviour before developing the implementation.

However, I gradually realised that TDD helped me divide a larger problem into smaller and more manageable tasks. Each test provided a clear objective and encouraged me to implement only the functionality that was required.

I also learned that tests can influence software design. For example, the requirement that the computer should hold when it has enough points to win required the strategy to consider the player's score rather than only the turn total.

Another important lesson was understanding the role of `xfail(strict=True)`. In item 9, the test failed with
`XPASS(strict)` after I had written the code, because I had forgotten to remove the mark. `strict=True` made sure that no
test stayed marked as failing once the code worked.

Overall, I believe that TDD contributes to sustainable programming by reducing unnecessary code, improving testability and making
future changes safer. Although the process may initially take more time, it can reduce the effort required for debugging and
maintaining the software in the future.

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

### What I did

### An open question

### What I think now

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did

### An open question

### What I think now

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did

### An open question

### What I think now

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

<!-- The sources you refer to in the text: at least one from the course and one from outside it. -->
