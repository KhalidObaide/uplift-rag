"""Hand-verified benchmark questions.

Each answer is a Paris 2024 result that occurred after the generation model's
knowledge cutoff and is findable in a single retrievable chunk.
"""

BENCHMARK: list[dict] = [
    {
        "question": "How many gold medals did Léon Marchand win at the 2024 Summer Olympics?",
        "reference": "Four gold medals.",
    },
    {
        "question": "Which French judoka won the men's +100 kg gold medal at the 2024 Summer Olympics?",
        "reference": "Teddy Riner.",
    },
    {
        "question": "Who defeated Carlos Alcaraz to win the men's singles tennis gold medal at the 2024 Summer Olympics?",
        "reference": "Novak Djokovic.",
    },
    {
        "question": "At which Olympic Games did Novak Djokovic win his first Olympic gold medal?",
        "reference": "The 2024 Summer Olympics in Paris.",
    },
    {
        "question": "Where did the opening ceremony of the 2024 Summer Olympics take place?",
        "reference": "Along the River Seine in Paris, rather than in a stadium.",
    },
    {
        "question": "Which two French sporting legends lit the Olympic cauldron at the 2024 Summer Olympics opening ceremony?",
        "reference": "Marie-José Pérec and Teddy Riner.",
    },
    {
        "question": "Who won the men's 100 metres at the 2024 Summer Olympics?",
        "reference": "Noah Lyles of the United States.",
    },
    {
        "question": "Which gymnast won the women's individual all-around gold medal at the 2024 Summer Olympics?",
        "reference": "Simone Biles.",
    },
    {
        "question": "How many gold medals did Katie Ledecky win at the 2024 Summer Olympics?",
        "reference": "Two gold medals.",
    },
    {
        "question": "Which country won the most total medals at the 2024 Summer Olympics?",
        "reference": "The United States.",
    },
]
