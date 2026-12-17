# The dice example

## What it does

The dice program rolls 5 dice. Each die produces a random value between 1 and 6 then summing the individual values together displaying the total on the terminal. The program first uses two main classes in `dice.py` to successfully run including the `Die` and `Hand` classes. Separating the responsibilities into different classes makes the program easier to understand, maintain and extend.

First, the [`Die`](src/dice/dice.py) class represents an individual die. It has the following responsibilities:

- initialises a die with 6 sides by default using a random generator.
- refuses a die with fewer than 2 sides, by raising a `ValueError`
- has no value (`None`) until it is rolled for the first time
- It then initialises its variables to the parameters passed in the constructor, storing the value obtained after rolling the die.
- Provides a method `Die.roll()` that generates a random number between 1 and the number of sides

A `Die` has the responsibility of creating of die type, determining how many sides it has, and holding the  value that has been rolled.

Secondly, the [`Hand`](src/dice/dice.py) class manages a collection of dice. It has the following responsibilities:

- By default initialises an object using a random generator. In this case it creates a list of `Die` objects as many as the parameter `count` says, and passes the same random generator to every die.
- The roll function rolls each die inside of the list of `Die` objects.
- `Hand.total()` sums the value of each rolled die that was output from the `roll()` method, however the total should give 0 before the first roll.

The `Hand` class is responsible for keeping track of how many dice are being rolled and summed.

The [`__main__.py`](src/dice/__main__.py) file uses the `Hand` class to execute the program and display
the results in the terminal.

On running the program for example four times, the following results were obtained simulating dice rolling and correctly calculating the total value of the dice:

| Execution | Rolled dice   | Total |
|-----------|---------------|-------|
| 1         | 6, 1, 4, 5, 6 | 22    |
| 2         | 3, 6, 2, 1, 6 | 18    |
| 3         | 4, 3, 4, 3, 1 | 15    |
| 4         | 2, 5, 2, 2, 3 | 14    |

The results demonstrate that the program can simulate dice rolling and correctly calculate the total value of the dice.

## The code

The method I found interesting is the constructor `Die.__init__` located in [`src/dice/dice.py`](src/dice/dice.py). It is called by `Hand.__init__` in the same file, which [`src/dice/__main__.py`](src/dice/__main__.py) uses, and by the tests in [`tests/dice/test_dice.py`](tests/dice/test_dice.py).

```python
def __init__(self, sides: int = 6, rng: random.Random | None = None) -> None:
    if sides < 2:
        raise ValueError(f"a die needs at least 2 sides, got {sides}")
    self.sides = sides
    self._rng = rng or random.Random()
    self.value: int | None = None
```

The constructor initialises the actual number of sides the die should have and sets the die to a standard six-sided die by default. If the number of sides is less than 2, it refuses to create the die and raises a `ValueError`. The constructor also uses an existing random number generator that is provided, otherwise it will create a new one. It then sets its own variables `sides`, `_rng` and `value`, where `value` is `None` until the die is rolled.

The approach of dependency injection makes this method interesting: it allows a random number generator to be passed from outside the class. The tests use this with `FixedRandom`, a fake generator that returns the numbers the test gives it. For example, `Die(rng=FixedRandom(4))` creates a die whose `roll()` must return 4, so the test knows the expected value. Without this approach, a test could not know which value a roll will give, making it difficult to test specific dice values and their expected totals. This design therefore makes the code easier to test.

## Measurements

The complexity of the methods in [`src/dice/dice.py`](src/dice/dice.py) was measured using two tools, `radon` and `complexipy`. Radon measures cyclomatic complexity, while Complexipy measures cognitive complexity.

The following command was executed to obtain the measurements:

```bash
uv run poe metrics
```

| Method          | Cyclomatic | Cognitive |
|-----------------|-----------:|----------:|
| `Die.__init__`  |   3        |    2      |
| `Die.roll`      |   1        |    0      |
| `Hand.__init__` |   3        |    1      |
| `Hand.roll`     |   2        |    0      |
| `Hand.total`    |   3        |    1      |

The results show that all five methods have relatively low complexity, making the code easier to understand, test and maintain. All methods received a cyclomatic complexity grade of A and passed the cognitive complexity analysis.

We can see that `Die.__init__` is the most complex in both cyclomatic and cognitive complexity, since it contains an `if` statement as well as the `or` condition for the `rng` variable which needs to check if the first `rng` parameter is present or not.

On the other hand, `Die.roll` is the simplest method, with a cyclomatic complexity of 1 and a cognitive complexity of 0.

## Test coverage

Figure 1 below is a coverage report, it shows that all the methods from `dice.py` ran while the tests ran, and that all lines are green. The coverage only shows that the lines ran, not that they were checked: that comes from the `assert`s in the tests.

![Coverage report for the dice package: every line is run by a test](img/coverage.png)

*Fig 1. The HTML coverage report for `src/dice/dice.py`: 19 statements, none missed, and a green bar on every line, including the `ValueError` on line 11.*

## Diagrams

### Class diagram

The following class diagram illustrates the structure of the `Die` and `Hand` classes, including their attributes, methods and composition relationship.

```mermaid
classDiagram
    Hand *-- Die

    class Die {
        +int sides
        +int value
        -Random _rng
        +__init__(sides, rng)
        +roll() int
    }

    class Hand {
        +list dice
        +__init__(count, rng)
        +roll() list
        +total() int
    }
```

### Flowchart

The following flowchart illustrates the sequence of operations when the dice program is executed, from the main function to the display of the results.

```mermaid
flowchart TD
    A["uv run python -m dice"] --> B["main()"]
    B --> C["Create Hand object"]
    C --> D["Create five Die objects"]
    D --> E["Call hand.roll()"]
    E --> F["Roll each die using Die.roll()"]
    F --> G["Call hand.total()"]
    G --> H["Calculate the sum of the dice values"]
    H --> I["Print dice values and total"]
```
