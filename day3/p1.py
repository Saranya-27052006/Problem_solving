def designerPdfViewer(h, word):
    # Write your code here
    length = len(word)
    breadth = 0
    for i in range(0,len(word)):
        ch = word[i]
        index = ord(ch) - ord('a')
        if(h[index] > breadth):
            breadth = h[index]
    return length * breadth


h = [1 ,3, 1, 3, 1, 4, 1, 3, 2,5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5 ,5, 5]
word = "torn"



print(designerPdfViewer(h,word))