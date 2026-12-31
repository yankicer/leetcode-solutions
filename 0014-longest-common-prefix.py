class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        """
        :type strs: List[str]
        :rtype: str
        """
        if strs == [] or ("" in strs):
            return ""
        if len(strs) == 1:
            return strs[0]

        cmmn_string = strs[0]
        for i in range(1, len(strs)):
            string1 = strs[i]
            cut = 0
            for j in range(len(string1)):
                if (j < len(cmmn_string)) and (cmmn_string[j] != string1[j]):
                    cut = len(cmmn_string) - j
                    cmmn_string = cmmn_string[:-cut]
                    break
                cmmn_string = cmmn_string[:len(string1)]
        return cmmn_string