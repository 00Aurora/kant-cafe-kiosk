# 카페 키오스크 만들기
# TODO를 1번부터 순서대로 채워 보세요. 자세한 설명은 README.md에 있습니다.

menus = [
    {"id": 1, "name": "아메리카노", "price": 3000},
    {"id": 2, "name": "라떼", "price": 4500},
    {"id": 3, "name": "쿠키", "price": 2500},
    {"id": 4, "name": "케이크", "price": 6500},
]

cart = []  # 주문 내역을 담을 리스트
total = 0

'''
1. 아메리카노 - 3000원
2. 라떼 - 4500원
3. 쿠키 - 2500원
4. 케이크 - 6500원'''

print("=== 카페 키오스크 ===")
# TODO 1. for문으로 menus를 돌면서 메뉴판을 출력하세요.
for a in menus:
    print(f" {a['id']}. {a['name']} - {a['price']}") 
print(" 0. 결제하기")

while True:
    choice = int(input("메뉴 번호: "))

    # TODO 2. choice가 0이면 반복문을 종료하세요.
    if choice == 0:
        break
    # TODO 3. for문과 if문으로 choice와 id가 같은 메뉴를 찾아 selected에 저장하세요.
    for menu in menus:
        if choice == menu["id"]:
            selected = menu
            #print(selected)
    
    # TODO 4. 메뉴를 찾지 못했다면 "없는 메뉴입니다. 다시 선택해주세요."를 출력하고
    #         메뉴 번호 입력으로 돌아가세요. (힌트: continue)
    if choice not in range(len(menus)+1):
        print("없는 메뉴입니다. 다시 선택해주세요.")
        continue
    # TODO 5. 수량을 입력받으세요.
    #         1보다 작으면 "수량은 1개 이상이어야 합니다."를 출력하고
    #         메뉴 번호 입력으로 돌아가세요.
    count = int(input("수량 입력: "))
    if count < 1:
        print("수량은 1개 이상이어야 합니다.")
        continue
    #print(count,"개")

    # TODO 6. 메뉴 이름, 가격, 수량을 딕셔너리로 만들어 cart에 추가하세요.
    #         (힌트: cart.append({"name": ..., "price": ..., "count": ...}))
    cart.append({"name": selected['name'], "price": selected['price'], "count": count})
    #print(cart)
    #break  # TODO 1~6을 모두 완성한 뒤 이 줄을 지우세요. (무한 루프 방지용)

# TODO 7. cart가 비어 있으면 "주문 내역이 없습니다."를 출력하세요.
#         비어 있지 않으면 for문으로 영수증을 출력하면서 합계를 계산하세요.
if len(cart) == 0:
    print("주문 내역이 없습니다.")
else:
    print("------계산------")
    for i in cart:
        print(f"메뉴: {i["name"]}, 수량: {i["count"]}, 가격: {i["price"]}원 ")
        sum = i["count"] * i["price"]
        total += sum
#    print(total)
# TODO 8. 합계가 10,000원 이상이면 10% 할인한 뒤 결제 금액을 출력하세요.
if total >= 10000:
    total = int(total * 0.9)
    print("10000원 이상 결제하셔서 10% 할인해드립니다.")
print("결제금액: ",total,"원")

