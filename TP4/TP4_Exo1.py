from requests.utils import requote_uri

nbchoix = float(input('Choississez un réel pour avoir sa table de multiplication : '))
result = []
iter = 0

for i in range(10):
    result.append(nbchoix*i)

for i in result:
    print(f'{nbchoix} * {iter} = {round(i, 2)}')
    iter += 1