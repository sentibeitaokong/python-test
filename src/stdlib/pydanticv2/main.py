from pydantic import ValidationError

from stdlib.pydanticv2.config import get_settings
from stdlib.pydanticv2.models import UserCreate


def main() -> None:
    # 1. 加载强类型配置
    settings = get_settings()
    print(settings)

    # 2. 校验合法的用户数据
    user = UserCreate(username='alice', email='1120996904@qq.com', password='12312312ssa')
    print(user)

    # 3. 校验非法密码，捕获 Pydantic ValidationError
    try:
        UserCreate(username='alice', email='1120996904@qq.com', password='112312')
    except ValidationError as exc:
        # errors() 返回结构化列表，包含出错路径 loc、原因 msg 和错误码 type
        err = exc.errors()[0]
        print(err['loc'], err['type'], err['msg'])  # ('password',) value_error ...


if __name__ == '__main__':
    main()
