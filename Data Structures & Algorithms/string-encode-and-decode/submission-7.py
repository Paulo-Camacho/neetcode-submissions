class Solution:
    # how is decode going to be called?
    # i call decode
    # my first thought it to make the input a deque that I popleft and then inside of decode i can grab the return value
    # how do i connect these two functions
    def encode(self, strs: List[str]) -> str:
        # just convert the list into a giant string with commas
        grab = ""
        for char in strs:
            grab += char 
            grab += "joemama"
        # print(grab)
        return(grab)
        # decode runs a number of word str times
    def decode(self, s: str) -> List[str]:
        # print(f'this is s:{s}')
        # print(f'this is s:{s}')

        s = s.split('joemama')
        answer = []
        for i in range(len(s) - 1):
            answer.append(s[i])
        # print(answer)
        return answer