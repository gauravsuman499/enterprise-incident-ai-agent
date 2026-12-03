TEST_CASES = [

    {
        "query":
        "authentication timeout connection pool exhausted",
        "expected_incident":
        "INC-0901",
    },

    {
        "query":
        "database timeout database connectivity issue",
        "expected_incident":
        "INC-0754",
    },

    {
        "query":
        "redis cache unavailable",
        "expected_incident":
        "INC-0915",
    },

    {
        "query":
        "dns lookup failure",
        "expected_incident":
        "INC-0916",
    },

    {
        "query":
        "certificate validation failed",
        "expected_incident":
        "INC-0917",
    },

    {
        "query":
        "memory consumption increasing continuously",
        "expected_incident":
        "INC-0918",
    },

    {
        "query":
        "high cpu usage causing slow responses",
        "expected_incident":
        "INC-0919",
    },

    {
        "query":
        "kafka backlog messages delayed",
        "expected_incident":
        "INC-0920",
    },

    {
        "query":
        "incorrect load balancer routing",
        "expected_incident":
        "INC-0921",
    },

    {
        "query":
        "deployment configuration failure",
        "expected_incident":
        "INC-0922",
    },

]