#!/usr/bin/env python3
import argparse
import random
import subprocess
import sys
from pathlib import Path

LOW = 45.0
HIGH = 50.0
BINARY = Path(__file__).resolve().parent / "cellular_linux"


def create_individual():
    """Create 4 random frequencies."""
    return [random.uniform(LOW, HIGH) for _ in range(4)]


def create_population(size):
    """Create a list of random individuals."""
    return [create_individual() for _ in range(size)]


def evaluate(individual):
    """Run the binary and return the 5 quality numbers."""
    command = [str(BINARY)] + [f"{value:.3f}" for value in individual]
    result = subprocess.run(
        command, capture_output=True, text=True, check=True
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


def mutate(individual, rate, strategy):
    """Change some frequencies, using the chosen strategy."""
    child = []
    for value in individual:
        if random.random() < rate:
            if strategy == "small":
                value += random.gauss(0, 0.3)
                value = min(HIGH, max(LOW, value))
            else:
                value = random.uniform(LOW, HIGH)
        child.append(value)
    return child


def next_generation(parents, args):
    """Keep the parents and add children until the population is full."""
    children = parents[:]
    while len(children) < args.population:
        parent_a, parent_b = random.sample(parents, 2)
        if random.random() < args.crossover:
            child = crossover(parent_a, parent_b)
        else:
            child = parent_a[:]
        children.append(mutate(child, args.mutation, args.strategy))
    return children


def get_args():
    """Read the parameters from the command line."""
    parser = argparse.ArgumentParser(description="Antenna genetic algorithm")
    parser.add_argument("--population", type=int, default=1000)
    parser.add_argument("--generations", type=int, default=20)
    parser.add_argument("--mutation", type=float, default=0.2)
    parser.add_argument("--crossover", type=float, default=0.8)
    parser.add_argument("--strategy", choices=["small", "random"],
                        default="small")
    args = parser.parse_args()

    if args.population < 2:
        parser.error("population must be 2 or more")
    if args.generations < 1:
        parser.error("generations must be 1 or more")
    if not 0 <= args.mutation <= 1:
        parser.error("mutation must be between 0 and 1")
    if not 0 <= args.crossover <= 1:
        parser.error("crossover must be between 0 and 1")
    return args


def main():
    """Run the genetic algorithm."""
    args = get_args()
    population = create_population(args.population)

    for generation in range(1, args.generations + 1):
        ranked = rank(population)
        score, best = ranked[0]
        print(f"Generation {generation}: score {score:.2f}",
              [round(value, 2) for value in best])
        population = next_generation(select(ranked), args)

    print("\nBest quality:", evaluate(best))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nBye!")
    except (OSError, subprocess.CalledProcessError) as error:
        print(f"[ERROR] Could not run the binary: {error}", file=sys.stderr)
        sys.exit(1)
