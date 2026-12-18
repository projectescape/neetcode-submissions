class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []

        countToWords = collections.defaultdict(list)

        for word in strs:
            count = [0 for i in range(26)]
            for char in word:
                count[ord(char)-ord('a')]+=1

            count=tuple(count)
            countToWords[count].append(word)
            

            
        
        return list(countToWords.values())
            
            
    

        