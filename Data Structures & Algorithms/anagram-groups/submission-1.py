class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # seen = {}
        # check = False
        # for word in strs:
        #     seen[word] = sorted(word)
        # output = []
        # for word in strs:
        #     for i, group in enumerate(output):
        #         if seen[group[0]] == seen[word]:
        #             output[i].append(word)
        #             check = True
        #     if not check:
        #         output.append([word])
        #     check = False
        # return output
        
        groups = {}
        for word in strs:
            key = "".join(sorted(word))
            if key not in groups:
                groups[key] = []
            groups[key].append(word)
        return list(groups.values())