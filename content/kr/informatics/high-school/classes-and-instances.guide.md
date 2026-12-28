## 교통 카드 수천만 장

교통 카드는 모두 똑같이 생겼지만 잔액은 저마다 달라요. ‘찍으면 요금이 빠지고, 충전하면 늘어난다’는 **방법**은 같고, 잔액과 번호라는 **값**만 다르지요. 방법을 한 번만 적고 값은 따로 갖게 하는 것이 클래스예요.

```py
class Card:
    def __init__(self, owner, money=0):
        self.owner = owner
        self.money = money

    def charge(self, won):
        self.money += won

    def ride(self, fare):
        if self.money < fare:
            return False
        self.money -= fare
        return True

a, b = Card("하린", 3000), Card("도윤")
b.charge(1000)
print(a.ride(1500), a.money, b.ride(1500), b.money)
---
True 1500 False 1000
```

a가 버스를 타도 b의 잔액은 그대로예요. 인스턴스마다 **자기 주머니**가 따로 있어요.

| 말 | 이 코드에서 |
| 클래스 | Card |
| 인스턴스(객체) | a, b |
| 속성 | owner, money |
| 메서드 | charge, ride |
| 생성자 | __init__ |

## self는 누구인가요?

`a.ride(1500)`은 사실 `Card.ride(a, 1500)`과 같아요. 점 앞에 있는 **a가 self로** 들어가요. 그래서 정의에는 괄호 안이 두 개인데 부를 때는 하나만 적어요.

‘나의 잔액’이라는 말은 누가 하느냐에 따라 뜻이 달라지지요? self는 ‘나’예요.

::: 두 가지 오류
? `self.money += won`에서 self를 빼고 `money += won`이라고 쓰면?
money는 이 함수 안에서만 쓰는 지역 변수로 여겨져요.
처음 값이 없으니 UnboundLocalError가 나요.
= 속성에는 언제나 self.을 붙여요
:::

`def ride(fare):`처럼 매개변수에서 빼먹으면 “2개를 받았는데 1개만 받을 수 있다”는 TypeError가 나와요. 하나만 적었는데 왜 2개라고 할까요? 이제 알 거예요. 점 앞의 객체가 몰래 들어가니까요.

## 리스트에 담아 다루기

```py
class Member:
    def __init__(self, name, books):
        self.name, self.books = name, books
    def level(self):
        return "다독왕" if self.books >= 20 else "새싹"

club = [Member("서아", 23), Member("시우", 8), Member("민지", 20)]
for m in club:
    print(m.name, m.level())
print(sum(m.books for m in club))
---
서아 다독왕
시우 새싹
민지 다독왕
51
```

이름 리스트와 권수 리스트를 따로 두면 하나만 정렬했다가 짝이 어긋나는 일이 생겨요. 객체로 묶으면 **값들이 함께 움직여요.**

## 상자 안을 직접 만지지 않기

`a.money = -5000`이라고 쓸 수도 있지만 그러면 잔액이 음수인 이상한 카드가 돼요. 값은 되도록 메서드를 통해 바꾸고, 메서드가 규칙(잔액이 모자라면 못 탄다)을 지키게 하세요. 계산 방법이 바뀌어도 메서드 안만 고치면 되니 쓰는 쪽은 바꿀 것이 없어요.

자판기의 버튼은 누구나 누르지만 속은 관리자만 여는 것과 같아요.

## 언제 클래스를 쓸까요?

- 값과 그 값을 다루는 함수가 **늘 붙어 다닐 때**
- 같은 종류의 것이 여러 개 있을 때 (학생, 몬스터, 책)
- 세 줄이면 끝나는 계산이라면 함수로 충분해요

이미 여러분은 객체를 쓰고 있었어요. `t.append(3)`의 t는 리스트 클래스의 인스턴스이고 append는 메서드예요.

## 해 보기: 다마고치 만들기

`Pet` 클래스를 만들어 보세요. 속성은 이름, 배부름(0~10), 기분(0~10). `feed()`는 배부름을 2 올리고, `play()`는 기분을 2 올리지만 배부름을 1 내려요. 두 값이 0보다 작거나 10보다 커지지 않게 하려면 어디를 고쳐야 할까요? 두 마리를 만들어 한 마리만 먹이고, 다른 한 마리가 그대로인지 확인하세요.
