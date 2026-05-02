#!/usr/bin/env python3
import argparse
import os
import sys

from lotr_sdk import Client, ClientConfig, Filter
from lotr_sdk import LOTRSDKError


def build_client() -> Client:
    api_key = os.environ.get("LOTR_API_KEY")
    try:
        return Client(config=ClientConfig(api_key=api_key))
    except LOTRSDKError as e:
        print(f"{type(e).__name__}: {e}", file=sys.stderr)
        sys.exit(1)


# --- Printers ---

def print_movie(movie) -> None:
    print(f"  id:                          {movie.id}")
    print(f"  name:                        {movie.name}")
    print(f"  runtime_in_minutes:          {movie.runtime_in_minutes}")
    print(f"  budget_in_millions:          {movie.budget_in_millions}")
    print(f"  box_office_revenue_in_millions: {movie.box_office_revenue_in_millions}")
    print(f"  academy_award_nominations:   {movie.academy_award_nominations}")
    print(f"  academy_award_wins:          {movie.academy_award_wins}")
    print(f"  rotten_tomatoes_score:       {movie.rotten_tomatoes_score}")


def print_quote(quote) -> None:
    print(f"  id:           {quote.id}")
    print(f"  dialog:       {quote.dialog}")
    print(f"  movie_id:     {quote.movie_id}")
    print(f"  character_id: {quote.character_id}")


def print_pagination(response) -> None:
    print(f"\n  [{response.total} total — page {response.page} of {response.pages}]")


# --- Command handlers ---

def build_filter(expressions: list[str]) -> Filter | None:
    if not expressions:
        return None
    f = Filter()
    for expr in expressions:
        f.raw(expr)
    return f


def cmd_movies_list(client: Client, args: argparse.Namespace) -> None:
    response = client.movies.list(limit=args.limit, page=args.page, offset=args.offset, sort=args.sort, filter_=build_filter(args.filter))
    for movie in response.docs:
        print_movie(movie)
        print()
    print_pagination(response)


def cmd_movies_get(client: Client, args: argparse.Namespace) -> None:
    movie = client.movies.get(args.id)
    print_movie(movie)


def cmd_movies_list_quotes(client: Client, args: argparse.Namespace) -> None:
    response = client.movies.list_quotes(args.id, limit=args.limit, page=args.page, offset=args.offset, sort=args.sort, filter_=build_filter(args.filter))
    for quote in response.docs:
        print_quote(quote)
        print()
    print_pagination(response)


def cmd_quotes_list(client: Client, args: argparse.Namespace) -> None:
    response = client.quotes.list(limit=args.limit, page=args.page, offset=args.offset, sort=args.sort, filter_=build_filter(args.filter))
    for quote in response.docs:
        print_quote(quote)
        print()
    print_pagination(response)


def cmd_quotes_get(client: Client, args: argparse.Namespace) -> None:
    quote = client.quotes.get(args.id)
    print_quote(quote)


# --- Argument parsing ---

def add_list_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--limit", type=int, help="Max results per page")
    parser.add_argument("--page", type=int, help="Page number")
    parser.add_argument("--offset", type=int, help="Number of results to skip")
    parser.add_argument("--sort", type=str, help="Sort field and direction, e.g. name:asc")
    parser.add_argument(
        "--filter",
        metavar="EXPR",
        action="append",
        default=[],
        help=(
            "Filter expression. Repeatable — multiple filters are AND-ed together. "
            "Operators: "
            "match: 'name=Gandalf', "
            "negate: 'name!=Frodo', "
            "include: 'race=Hobbit,Human', "
            "exclude: 'race!=Orc,Goblin', "
            "exists: 'name', "
            "not exists: '!name', "
            "regex: 'name=/foot/i', "
            "lt/gt/gte/lte: 'budgetInMillions<100', 'academyAwardWins>0', 'runtimeInMinutes>=160'."
        ),
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="LOTR SDK CLI")
    resource_sub = parser.add_subparsers(dest="resource", required=True)

    # movies
    movies_parser = resource_sub.add_parser("movies")
    movies_sub = movies_parser.add_subparsers(dest="command", required=True)

    p = movies_sub.add_parser("list", help="List all movies")
    add_list_args(p)
    p.set_defaults(func=cmd_movies_list)

    p = movies_sub.add_parser("get", help="Get a movie by ID")
    p.add_argument("id", help="Movie ID")
    p.set_defaults(func=cmd_movies_get)

    p = movies_sub.add_parser("list-quotes", help="List quotes for a movie")
    p.add_argument("id", help="Movie ID")
    add_list_args(p)
    p.set_defaults(func=cmd_movies_list_quotes)

    # quotes
    quotes_parser = resource_sub.add_parser("quotes")
    quotes_sub = quotes_parser.add_subparsers(dest="command", required=True)

    p = quotes_sub.add_parser("list", help="List all quotes")
    add_list_args(p)
    p.set_defaults(func=cmd_quotes_list)

    p = quotes_sub.add_parser("get", help="Get a quote by ID")
    p.add_argument("id", help="Quote ID")
    p.set_defaults(func=cmd_quotes_get)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    try:
        args.func(build_client(), args)
    except LOTRSDKError as e:
        print(f"{type(e).__name__}: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
