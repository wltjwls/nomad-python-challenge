from random import randint

playing = True

print ("번호 맞추기 게임입니다. \n느낌이 오는 숫자를 입력해보세요! (범위: 1~50)")
user_choice = int(input("번호를 맞춰보세요~: "))

pc_choice = randint(1,50)

while playing:
    if user_choice == pc_choice:
        print("딩동댕!")
        playing = False
        print("당신을 천재로 임명합니다!")
        break
    elif user_choice > pc_choice:
        print("조금만 더 작게 입력해보세요~")
    elif user_choice < pc_choice:
        print("조금만 더 크게 입력해보세요~")
    elif user_choice != pc_choice:
        print("땡!")

    user_choice = int(input("번호를 맞춰보세요~: "))

