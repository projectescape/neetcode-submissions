class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []

        countToWords = {}

        for word in strs:
            count = [0 for i in range(26)]
            for char in word:
                count[ord(char)-ord('a')]+=1

            count=tuple(count)
            wordList=countToWords.get(count, [])
            wordList.append(word)

            countToWords[count]=wordList
        
        for key, val in countToWords.items():
            ans.append(val)
            
        return ans

        