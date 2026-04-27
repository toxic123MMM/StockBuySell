def calculateProfits(arr,arr_size):
    profit = 0
    for i in range(1,arr_size):
        #IF the current element is greater than last element then we will but the previous day and sell it the current day. 
        if arr[i]>arr[i-1]:
            #calculate profit
            profit += arr[i] - arr[i-1]
    return profit
    #prices for 7 days
prices = [635,235,246,576,785,966,123]
profit = calculateProfits(prices,len(prices))
print("Max Profit : ",profit)
