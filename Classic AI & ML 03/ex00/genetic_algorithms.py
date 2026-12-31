
#!/usr/bin/env python3

import random
import subprocess
import sys
from pathlib import Path

LOW = 45.0
HIGH = 50.0
BINARY = Path(__file__).resolve().parent / "cellular_linux"


def create_individual():
    """Create an individual with 4 random frequencies."""
    return [random.uniform(LOW, HIGH) for _ in range(4)]


def create_population(size):
    """Create a population containing size individuals."""
    return [create_individual() for _ in range(size)]


def evaluate(individual):
    """Run the binary and return the 5 quality numbers."""
    command = [str(BINARY)] + [f"{value:.3f}" for value in individual]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=True
    )

    lines = result.stdout.splitlines()[1:]
    return [float(line.split(":")[1]) for line in lines]


def fitness(individual):
    """Return one score: a bigger score is better."""
    return sum(evaluate(individual))


def rank(population):
    """Return (score, individual) pairs, the best first."""
    scored = [(fitness(individual), individual) for individual in population]
    scored.sort(reverse=True)
    return scored


def select(ranked):
    """Keep the best 20% of the individuals."""
    count = max(2, len(ranked) // 5)
    return [individual for score, individual in ranked[:count]]


def crossover(parent_a, parent_b):
    """Mix two parents to make one child."""
    child = []
    for i in range(4):
        child.append(random.choice([parent_a[i], parent_b[i]]))
    return child

def mutate(individual, rate):
    """Change some frequencies a little."""
    child = []
    for value in individual:
        if random.random() < rate:
            value += random.gauss(0, 0.3)      # small random change
            value = min(HIGH, max(LOW, value))
        child.append(value)
    return child


def next_generation(parents, size, crossover_rate, mutation_rate):
    """Keep the parents and add children until the population is full."""
    children = parents[:]
    while len(children) < size:
        parent_a, parent_b = random.sample(parents, 2)
        if random.random() < crossover_rate:
            child = crossover(parent_a, parent_b)
        else:
            child = parent_a[:]
        children.append(mutate(child, mutation_rate))
    return children


def main():
    """Run the genetic algorithm."""
    population = create_population(1000)

    for generation in range(1, 21):
        ranked = rank(population)
        score, best = ranked[0]
        print(f"Generation {generation}: score {score:.2f}",
              [round(value, 2) for value in best])
        population = next_generation(select(ranked), 1000, 0.8, 0.2)

    print("\nBest quality:", evaluate(best))


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\nBye!")

    except (OSError, subprocess.CalledProcessError) as error:
        print(f"[ERROR] Could not run the binary: {error}", file=sys.stderr)
        sys.exit(1)

