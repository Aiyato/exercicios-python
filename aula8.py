import random
alunos = ['joao', 'mario', 'ana', 'carlos']
sorteio = random.choice(alunos)
random.shuffle(alunos)
print(f"a ordem de apresentacao dos alunos e: {alunos}")