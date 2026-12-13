
def fn_outer(num1):
    def fn_inner(num2):
        sum = num1 + num2
        print(f'求和结果：{sum}')
    return fn_inner

fn_inner = fn_outer(10)
fn_inner(20)
print('_'*50)

fn_outer(100)(200)