import argparse
import os
import sys

from SPARQLWrapper import JSON, SPARQLWrapper, TURTLE

DEFAULT_ENDPOINT = os.environ.get("FUSEKI_ENDPOINT", "http://localhost:3030/publications/sparql")
PREFIX = "PREFIX : <http://aispire.example.org/publications/>\n\n"

INTENT_QUERIES = {
    "list authors at NeurIPS": {
        "type": "SELECT",
        "query": PREFIX + "SELECT DISTINCT ?author\nWHERE {\n    ?paper a :Paper ;\n           :author ?author ;\n           :publishedAt :NeurIPS .\n}\nORDER BY ?author\n",
    },
    "papers per topic": {
        "type": "SELECT",
        "query": PREFIX + "SELECT ?topic (COUNT(?paper) AS ?paperCount)\nWHERE {\n    ?paper a :Paper ;\n           :hasTopic ?topic .\n}\nGROUP BY ?topic\nORDER BY DESC(?paperCount)\n",
    },
    "top 5 cited": {
        "type": "SELECT",
        "query": PREFIX + "SELECT ?paper ?citationCount\nWHERE {\n    ?paper a :Paper ;\n           :citationCount ?citationCount .\n}\nORDER BY DESC(?citationCount)\nLIMIT 5\n",
    },
    "paper graph": {
        "type": "CONSTRUCT",
        "query": PREFIX + "CONSTRUCT { ?paper ?p ?o }\nWHERE {\n    ?paper a :Paper ;\n           ?p ?o .\n}\nLIMIT 50\n",
    },
    "has prolific author": {
        "type": "ASK",
        "query": PREFIX + "ASK {\n  {\n    SELECT ?author (COUNT(?paper) AS ?paperCount)\n    WHERE {\n      ?paper a :Paper ;\n             :author ?author .\n    }\n    GROUP BY ?author\n    HAVING (COUNT(?paper) > 10)\n  }\n}\n",
    },
}


def supported_intents():
    return sorted(INTENT_QUERIES.keys())


def query_for_intent(intent):
    if intent not in INTENT_QUERIES:
        raise ValueError(
            f"Unknown intent '{intent}'. Supported intents: {', '.join(supported_intents())}."
        )
    return INTENT_QUERIES[intent]["query"]


def query_type_for_intent(intent):
    if intent not in INTENT_QUERIES:
        raise ValueError(
            f"Unknown intent '{intent}'. Supported intents: {', '.join(supported_intents())}."
        )
    return INTENT_QUERIES[intent]["type"]


def execute_intent(intent, endpoint=None):
    endpoint = endpoint or DEFAULT_ENDPOINT
    query = query_for_intent(intent)
    query_type = query_type_for_intent(intent)

    sparql = SPARQLWrapper(endpoint)
    sparql.setQuery(query)

    if query_type == "ASK":
        sparql.setReturnFormat(JSON)
        result = sparql.query().convert()
        return result.get("boolean", False)

    if query_type == "SELECT":
        sparql.setReturnFormat(JSON)
        result = sparql.query().convert()
        return result.get("results", {}).get("bindings", [])

    if query_type == "CONSTRUCT":
        sparql.setReturnFormat(TURTLE)
        return sparql.query().convert().decode("utf-8")

    raise RuntimeError(f"Unknown SPARQL type: {query_type}")


def build_parser():
    parser = argparse.ArgumentParser(
        description="Dispatch a fixed intent to a publications SPARQL query."
    )
    parser.add_argument(
        "intent",
        help="Fixed natural-language intent to dispatch.",
    )
    parser.add_argument(
        "--endpoint",
        default=DEFAULT_ENDPOINT,
        help="SPARQL endpoint URL (default: %(default)s).",
    )
    return parser


def main(argv=None):
    argv = argv or sys.argv[1:]
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.intent not in INTENT_QUERIES:
            parser.error(
                f"Unknown intent '{args.intent}'. Supported intents: {', '.join(supported_intents())}."
            )

        query_type = query_type_for_intent(args.intent)
        result = execute_intent(args.intent, endpoint=args.endpoint)

        if query_type == "ASK":
            print("True" if result else "False")
            return 0

        if query_type == "SELECT":
            for row in result:
                values = [row.get(var, {}).get("value", "") for var in row.keys()]
                print("\t".join(values))
            return 0

        if query_type == "CONSTRUCT":
            print(result)
            return 0

    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
