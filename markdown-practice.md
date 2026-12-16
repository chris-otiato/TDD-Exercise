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

The results demonstrate that the program can simulate
dice rolling and correctly calculate the total value
of the dice.

## The code

## Measurements

## Test coverage

## Diagrams