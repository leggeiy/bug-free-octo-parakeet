import pytest
from calculate.calculator_program import calculate

def test_calculate_addition():
    assert calculate(1, 1, '+') == 2

def test_calculate_division():
    assert calculate(8, 2, '/') == 4

def test_calculate_unknown_operation():
    assert calculate(5, 5, 'tidak diketahui') == "Operasi tidak dikenal."

'''
Tugas. Saat ini ada tiga unit-test yang sudah dibuat
Program mengecek apakah kalkulator berfungsi dengan benar untuk operasi penjumlahan, pembagian dan operasi yang tidak dikenal
Kamu perlu menambahkan minimal tes untuk operasi berikut:
1. Pengurangan
2. Perkalian
Akan lebih keren kalau kamu bisa membuat dan menambahkan tes-tes tambahan
'''
def test_calculate_subtraction():
    assert calculate(100, 33, "-") == 67.0

def test_calculate_multiplication():
    assert calculate(100, 43, "*") == 4300.0

def test_calculate_divby0():
    assert calculate(1, 0, "/") == "Error: Pembagian dengan nol."
    
    