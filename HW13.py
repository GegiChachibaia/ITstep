import sys
#ამოცანა 1
def even(n):
    i = 1
    while i <= n:
        if i % 2 == 0 :
            yield i
        i += 1

n = int(input('Please enter a number: '))
for j in even(n):
    print(j)

#ამოცანა 2
gen_expression = sum(x*x for x in range(10) if x % 2 == 1)
print(gen_expression)

#ამოცანა 3
def my_chain(*iterables):
    for item in iterables:
        yield from item
print(list(my_chain([1,2],(3,4),'ab')))

#ამოცანა 4
lst = [x*x for x in range(1,100001)]
gen_exp = (x*x for x in range(1,100001))

print(sys.getsizeof(lst))
print(sys.getsizeof(gen for gen in gen_exp))
# აქ განსხვავება ამხელა იმიტომ არის, რომ ლისტის შემთხვევაში კოდი ყველა რიცხვს ინახავს მეხსიერებაში და აგდებს ერთ ლისტში, გენერატორის შემთხვევაში
# კი რიცხვს ინახავს მხოლოდ მაშინ როდესაც აბრუნებს, ანუ გამოძახების მომენტში იყენებს მხოლოდ გამოსაძახებელ რიცხვს და აბრუნებს მას მხოლოდ ისე რომ არ ინახავს მეხსიერებაში