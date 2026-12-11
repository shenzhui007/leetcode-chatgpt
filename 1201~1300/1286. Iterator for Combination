class CombinationIterator:
    def __init__(self, characters: str, combinationLength: int):
        self.characters=characters
        self.k=combinationLength
        self.indices=list(range(self.k))
        self.ready=True

    def next(self) -> str:
        result="".join(self.characters[i] for i in self.indices)
        n=len(self.characters)
        i=self.k-1
        while i>=0 and self.indices[i]==n-self.k+i:
            i-=1
        if i<0:
            self.ready=False
        else:
            self.indices[i]+=1
            for j in range(i+1,self.k):
                self.indices[j]=self.indices[j-1]+1
        return result

    def hasNext(self) -> bool:
        return self.ready
