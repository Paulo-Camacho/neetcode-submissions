class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # so i am given a list and what the grader wants is a list of lists that holds the same pot of words
        # i can sort strs[i] and place it inside of a list
        # how would i add to parent[i] if i see an occurance of a similiar word in the future
        # i can use a hashset to store the indice and treat that as a look up table to append to parent
        parent = []
        h = {}
        level = 0
        for i in range(len(strs)):
            word = strs[i]
            clean = "".join(sorted(word))
            # print(f'i: {i} parent: {parent}')
            if clean in h:
                # if word not in parent[h[clean]]:
                parent[h[clean]].append(word)
            else:
                # this is going to make the init entry logic
                h[clean] = level # this is the hashy logic
                parent.append([word])
                level += 1

            # print(f'i: {i} parent: {parent} h: {h}')
            
        return parent
                


            

