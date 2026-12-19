questions = [
    ["Who is Shah Rukh Khan?", "WWE Wrestler", "Plumber", "Actor", "Astronaut", 3],
    ["What is the capital of France?", "Berlin", "Paris", "Rome", "London", 2],
    ["Which planet is known as the Red Planet?",
        "Earth", "Venus", "Mars", "Jupiter", 3],
    ["What is the largest mammal?", "Shark",
        "Blue Whale", "Elephant", "Giraffe", 2],
    ["Who wrote 'Romeo and Juliet'?", "William Shakespeare",
        "Jane Austen", "Charles Dickens", "Homer", 1],
    ["What is the square root of 64?", "8", "10", "6", "12", 1],
    ["Which country is known as the Land of the Rising Sun?",
        "India", "South Korea", "Japan", "China", 3],
    ["Who painted the Mona Lisa?", "Claude Monet", "Pablo Picasso",
        "Leonardo da Vinci", "Vincent van Gogh", 3],
    ["What is the fastest land animal?", "Horse", "Lion", "Cheetah", "Elephant", 3],
    ["Which ocean is the largest?", "Indian Ocean",
        "Pacific Ocean", "Atlantic Ocean", "Arctic Ocean", 2],
    ["What is the smallest country in the world?", "San Marino",
        "Vatican City", "Monaco", "Liechtenstein", 2]
]

prizes = [100000, 320000, 400000, 450000,  500000, 1000000, 2000000, 3000000, 4000000, 5000000, 6000000]

total_prize = 0

for i, question in enumerate(questions):
    print(question[0])
    print(f'\na. {question[1]}')
    print(f'\nb. {question[2]}')
    print(f'\nc. {question[3]}')
    print(f'\nd. {question[4]}\n')

    # check if the answer is correct

    a = int(input("Enter your answer. 1 for a, 2 for b, 3 for c, 4 for d: "))
    if (question[5] == a):
        print("Correct answer")
    else:
        print(f"Wrong answer, the correct answer is option {question[5]}")
        print("Better luck next time")
        break
    
    total_prize += prizes[i]
    print(f"Your current prize money is: {total_prize}")
