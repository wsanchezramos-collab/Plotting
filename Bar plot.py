import matplotlib.pyplot as plt
word = 'brontasaurus'
d = dict()
for letter in word:
    d[letter] = d.get(letter,0)+1
plt.bar(d.keys(),d.values())
plt.title('Dinosuar')
plt.show()




#def make_hist(data,n_bins):
    #plt.hist(data,bins = n_bins)
    #plt.title("height")
    #plt.show()
#data = [2,4,6,4,4,5,6,3,4,5,4,6,4,5,7,8]
#make_hist(data,10)
