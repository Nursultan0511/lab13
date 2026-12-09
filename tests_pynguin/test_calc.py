#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_30 = b'a!"E'
    var_42 = calc_.gpa(scores=var_30)
    assert var_42 == pytest.approx(1.25, abs=0.01, rel=0.01)


def test_1():
    var_30 = calc_.scholarship(gpa_val=True, credits=False, has_violation=set())
    assert var_30 == 0


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x0eR \xe1\x9b\x06k\xcd\xbfd\xfe\x83j\x91\x9d\xecc")


def test_3():
    var_30 = calc_.scholarship(gpa_val=True, credits=False, has_violation=set())
    assert var_30 == 0
    var_61 = calc_.total_score(
        att=0, lab=var_30, quiz1=var_30, quiz2=var_30, exam=var_30
    )
    assert var_61 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_30)


def test_4():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-20)


def test_5():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-574.2, credits=-1245, has_violation={2475.19, True, True}
        )


def test_6():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=3.4,
            lab=True,
            quiz1=True,
            quiz2=-1792.92,
            exam=complex(-1048.823, -912.0),
        )


def test_7():
    var_30 = calc_.scholarship(gpa_val=3.0, credits=1464.76, has_violation=False)
    assert var_30 == 50
    var_51 = lambda *args, **kwargs: False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_30, lab=var_51, quiz1=var_30, quiz2=var_51, exam=var_30
        )


def test_8():
    var_0 = bytes
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=225, credits=False, has_violation=var_0)


def test_9():
    var_30 = calc_.scholarship(gpa_val=True, credits=False, has_violation=set())
    assert var_30 == 0
    var_52 = True
    var_53 = calc_.total_score(
        att=var_30, lab=var_30, quiz1=var_30, quiz2=var_30, exam=var_52
    )
    assert var_53 == 1
    var_61 = list
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-3104.56, lab=-2681, quiz1=var_61, quiz2=var_61, exam=var_61
        )


def test_10():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=-574.2,
            quiz1=[-3098.46, 2094.8, ",b"],
            quiz2={"Оноо 0-100 хооронд байх ёстой: ": True, "C": True},
            exam=lambda *args, **kwargs: False,
        )


def test_11():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=2, credits=-2371.41, has_violation=-2152)


def test_12():
    var_39 = abs
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=779.82, quiz1=var_39, quiz2=None, exam=var_39)


def test_13():
    var_30 = calc_.scholarship(gpa_val=True, credits=False, has_violation=set())
    assert var_30 == 0
    var_52 = False
    var_53 = calc_.total_score(
        att=var_30, lab=var_30, quiz1=var_30, quiz2=var_30, exam=var_52
    )
    assert var_53 == 0
    var_59 = calc_.scholarship(
        gpa_val=var_52, credits=False, has_violation=(True, -185.04, "B")
    )
    assert var_59 == 0


def test_14():
    var_30 = b"XJ\xda\xf9"
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_30)


def test_15():
    var_30 = calc_.scholarship(gpa_val=True, credits=False, has_violation=set())
    assert var_30 == 0
    var_42 = (
        lambda *args, **kwargs: 'C:\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n:D'
    )
    with pytest.raises(ValueError):
        calc_.total_score(att=var_30, lab=var_30, quiz1=4960.08, quiz2="", exam=var_42)


def test_16():
    var_30 = calc_.scholarship(gpa_val=True, credits=False, has_violation=set())
    assert var_30 == 0
    var_61 = calc_.total_score(
        att=0, lab=var_30, quiz1=var_30, quiz2=var_30, exam=var_30
    )
    assert var_61 == 0


def test_17():
    var_30 = calc_.scholarship(gpa_val=3.0, credits=1464.76, has_violation=False)
    assert var_30 == 50


def test_18():
    var_30 = calc_.scholarship(gpa_val=True, credits=False, has_violation=set())
    assert var_30 == 0
    var_56 = int
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_30, lab=var_30, quiz1=-1818, quiz2="a~{v*T4#", exam=var_56
        )


def test_19():
    var_30 = calc_.scholarship(gpa_val=True, credits=False, has_violation=set())
    assert var_30 == 0
    var_52 = -238.77
    with pytest.raises(ValueError):
        calc_.total_score(att=var_30, lab=var_30, quiz1=var_30, quiz2=3.4, exam=var_52)


def test_20():
    var_30 = calc_.scholarship(gpa_val=True, credits=False, has_violation=set())
    assert var_30 == 0
    var_52 = 502.77
    with pytest.raises(ValueError):
        calc_.total_score(att=var_30, lab=var_30, quiz1=var_30, quiz2=3.4, exam=var_52)


def test_21():
    var_30 = calc_.scholarship(gpa_val=3.0, credits=1464.76, has_violation=False)
    assert var_30 == 50
    var_51 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_51, lab=var_51, quiz1=var_51, quiz2=var_30, exam=True)
