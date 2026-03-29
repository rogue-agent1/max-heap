#!/usr/bin/env python3
"""Max heap from scratch."""
import sys

class MaxHeap:
    def __init__(self): self.data = []
    def _swap(self, i, j): self.data[i], self.data[j] = self.data[j], self.data[i]
    def _sift_up(self, i):
        while i > 0:
            p = (i-1)//2
            if self.data[i] > self.data[p]: self._swap(i, p); i = p
            else: break
    def _sift_down(self, i):
        n = len(self.data)
        while True:
            largest = i; l, r = 2*i+1, 2*i+2
            if l < n and self.data[l] > self.data[largest]: largest = l
            if r < n and self.data[r] > self.data[largest]: largest = r
            if largest == i: break
            self._swap(i, largest); i = largest
    def push(self, val): self.data.append(val); self._sift_up(len(self.data)-1)
    def pop(self):
        self._swap(0, len(self.data)-1); val = self.data.pop()
        if self.data: self._sift_down(0)
        return val
    def peek(self): return self.data[0]
    def __len__(self): return len(self.data)

def main():
    h = MaxHeap()
    for x in [5,3,8,1,4,7,9,2]: h.push(x)
    result = []
    while h: result.append(h.pop())
    print(f"Max heap sort (desc): {result}")

if __name__ == "__main__": main()
