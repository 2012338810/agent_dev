import os
import json


def validate_case(case):
    ans=[]
    my_keys={"id","title","priority","steps","expected"}
    if case.keys() != my_keys:
        ans.append("缺少标准键中的 %s 键" % (my_keys-case.keys()))
    if "id" in case and not isinstance(case["id"],str):
            ans.append("id 类型不合法")
    elif "id" in case and len(case["id"])==0:
        ans.append("id 字符串为空值")
    if "title" in case and not isinstance(case["title"], str):
        ans.append("title 类型不合法")
    elif "title" in case and len(case["title"])==0:
        ans.append("title字符串为空值")
    if "expected" in case and not isinstance(case["expected"], str):
        ans.append("expected 类型不合法")
    elif "expected" in case and len(case["expected"])==0:
        ans.append("expected字符串为空值")
    if "priority" in case and case["priority"] not in ["高","中","低"]:
        ans.append("priority 不在标准的 '高','中','低'之中")
    if "steps" in case and not isinstance(case["steps"], list):
        ans.append("step 类型不是列表")
    elif "steps" in case and len(case["steps"])<2:
        ans.append("steps 小于两步")
    elif "steps" in case:
        for step in case["steps"]:
            if isinstance(step,str) ==False:
                ans.append("steps 中的 %s 不是字符串" % step)
    return ans

def load_cases(path) -> list:
    file=os.path.join(path,"cases.json")
    if not os.path.exists(file):
        print("cases.json不存在")
        return None
    with open(file,"r",encoding="utf-8") as f:
        cases= json.load(f)
        for case in cases:
            print(validate_case(case))
        return cases

def save_cases(path,cases)->None:
    file=os.path.join(path,"cases.json")
    if not os.path.exists(file):
        print("cases.json不存在")
    else:
        with open(file,"w",encoding="utf-8") as f:
            json.dump(cases, f, ensure_ascii=False, indent=2)

def update_case(path,case_id,update)->bool:
    file=os.path.join(path,"cases.json")
    with open(file,"r",encoding="utf-8") as f:
        cases=json.load(f)
    for case in cases:
        if case["id"]==case_id:
            case.update(update)
            with open(file,"w",encoding="utf-8") as s:
                json.dump(cases,s,ensure_ascii=False,indent=2)
            return True
    return False

def load_requirements(path)->list:
    file=os.path.join(path,"requirements.json")
    if not os.path.exists(file):
        print("requirements.json不存在")
        return None
    with open(file,"r",encoding="utf-8") as f:
        requirements= json.load(f)
        return requirements


if __name__ == "__main__":
    BASE=os.path.dirname(os.path.abspath(__file__))
    URL=os.path.join(BASE,"data")
    print(URL)
    is_cases=load_cases(URL)
    print(is_cases)

    print(update_case(URL,"TC-003",{"priority":"高"}))

    print(update_case(URL,"TC-999",{"priority":"高"}))

    is_cases=load_cases(os.path.join(URL,"date"))
    print(is_cases)

    cases = load_cases(URL)
    print(cases)
    save_cases(URL, cases)
    cases2 = load_cases(URL)
    print(cases2)
    save_cases(URL, [])
    cases3=load_cases(URL)
    print(cases3)
    save_cases(URL, cases)