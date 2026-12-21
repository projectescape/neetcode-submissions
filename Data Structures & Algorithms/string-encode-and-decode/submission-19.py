class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ""
        for s in strs:
            ans+=(str(len(s)) + "_"+ s)
        
        return ans

    def decode(self, s: str) -> List[str]:
        ans = []

        i = 0
        while i < len(s):
            curr_size = "";

            while s[i]!="_":
                curr_size+=s[i]
                i+=1
            print("size is: ", curr_size)
            curr_size=int(curr_size)
            i+=1

            ans.append(s[i:i+curr_size])
            i=i+curr_size
        
        return ans

