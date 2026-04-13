"""
Алгоритмы сортировки
"""

from __future__ import annotations
from typing import Any
from comp_swap_container import CompSwapList


def trivial_sort2(data: CompSwapList[Any]):
    """
    Сортирует контейнер из 2 и менее элементов

    :param data: data to sort inplace
    :type data: MutableSequence[Ordered]
    """
    if len(data) <= 1:
        pass
    if len(data) > 2:
        raise ValueError("Просили не больше 2!")
    if data.less(1, 0):
        data.swap(0, 1)

def bubble_sort(data):
    n = len(data)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if data.less(j + 1, j):
                data.swap(j, j + 1)

def merge_sort(data):
    def merge_sort_rec(l, r):
        if r - l <= 1:
            return

        m = (l + r) // 2
        merge_sort_rec(l, m)
        merge_sort_rec(m, r)

        temp = []
        i, j = l, m

        while i < m and j < r:
            if data.less(i, j):
                temp.append(data[i])
                i += 1
            else:
                temp.append(data[j])
                j += 1

        while i < m:
            temp.append(data[i])
            i += 1

        while j < r:
            temp.append(data[j])
            j += 1

        for k in range(len(temp)):
            data[l + k] = temp[k]

    merge_sort_rec(0, len(data))