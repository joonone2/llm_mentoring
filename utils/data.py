# GSM8K 벤치마크 샘플
# Cobbe et al. (2021) "Training Verifiers to Solve Math Word Problems"
# https://arxiv.org/abs/2110.14168

PROBLEMS = [
    {
        "id": 1,
        "question": "Janet's ducks lay 16 eggs per day. She eats three for breakfast every morning and bakes muffins for her friends every day with four. She sells the remainder at the farmers' market daily for $2 per fresh duck egg. How much in dollars does she make every day at the farmers' market?",
        "answer": "18",
    },
    {
        "id": 2,
        "question": "A robe takes 2 bolts of blue fiber and half that much white fiber. How many bolts in total does it take?",
        "answer": "3",
    },
    {
        "id": 3,
        "question": "Josh decides to try flipping a house. He buys a house for $80,000 and then puts in $50,000 in repairs. This increased the value of the house by 150%. How much profit did he make?",
        "answer": "70000",
    },
    {
        "id": 4,
        "question": "There are 15 trees in the grove. Grove workers will plant trees in the grove today. After they are done, there will be 21 trees. Grove workers planted 4 trees in the morning. How many trees did they plant in the afternoon?",
        "answer": "2",
    },
    {
        "id": 5,
        "question": "Leah had 32 chocolates and her sister had 42. If they ate 35, how many pieces do they have left in total?",
        "answer": "39",
    },
]

# Few-shot CoT에서 사용할 예시 (GSM8K 학습셋 기반)
FEW_SHOT_EXAMPLES = [
    {
        "question": "There are 3 cars in the parking lot. 2 more cars arrive. How many cars are in the parking lot?",
        "cot": "There are 3 cars already. 2 more arrive. Now there are 3 + 2 = 5 cars.",
        "answer": "5",
    },
    {
        "question": "Olivia has $23. She bought five bagels for $3 each. How much money does she have left?",
        "cot": "5 bagels for $3 each costs 5 × 3 = $15. 23 - 15 = $8 left.",
        "answer": "8",
    },
]
