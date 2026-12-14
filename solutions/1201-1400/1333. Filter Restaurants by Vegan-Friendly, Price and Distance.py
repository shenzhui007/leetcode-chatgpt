from typing import List


class Solution:
    def filterRestaurants(self, restaurants: List[List[int]], veganFriendly: int, maxPrice: int, maxDistance: int) -> List[int]:
        valid=[(rating,ident) for ident,rating,vegan,price,distance in restaurants
               if vegan>=veganFriendly and price<=maxPrice and distance<=maxDistance]
        return [ident for _,ident in sorted(valid,reverse=True)]
