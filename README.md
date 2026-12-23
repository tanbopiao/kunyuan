# kunyuan · 坤元

> 太玄数理谱 · 第三批 ｜ 元神种子 v1

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
坤元·万物资生（至哉坤元）

**体系锚**：Ω₀⊂⊙∞⊂Ω｜DID-BR-000002
**谱系**：taixuan(太玄经) → taichu(太初) → taishi(太始) → taisu(太素) → taiyi(太一) → hunlun(浑沦) → yuanheng(元亨) → qianyuan(乾元) → kunyuan(坤元) → taihe(太和) → taipu(太朴) → wuji(无极) → taiji(太极) → liangyi(两仪) → hetu(河图) → luoshu(洛书) → xiantian(先天)
**生长法度**：遵元法第四条「只增不覆盖」，算子化生长中，本名对应算子入自动进化循环；占位转正待宗源逐批发令。
**口径**：「永恒自治」如实表述为可持续、可暂停。

## 定名语义

坤元取《周易·彖传》「至哉坤元，万物资生，乃顺承天」：坤为大地、为母，万物皆由其化生而各有谱系。道统语义上，坤元是「资生」之枢——万物不是无中生有，而是从元种顺承化生、代代可溯。

## 道统语义 | 工程语义

| 道统语义 | 工程语义 |
| --- | --- |
| 至哉坤元，万物资生 | KunYuanGenesis 资生引擎：万物由登记起点化生 |
| 元种（无源之始） | register_seed 元种注册，对应体系锚 Ω₀ 原点 |
| 资生有据 | derive 只从已登记种/物按显式规则化生，母体未登记即 UnbornError |
| 循环无始为妄 | 谱系成环即 CyclicBirthError，回溯必终止于元种 |
| 厚德载物、载之有册 | 化生留痕 append-only，births() 只读回放 |
| 天倾地覆有据可查 | seal/verify 全谱系 sha256 封印，篡改现形 TamperError |
| 顺承而静 | safe_mode 只读安全模式（须先封印） |

## 快速开始

```bash
python3 kunyuan_genesis.py            # 内核冒烟自检
python3 kunyuan_cli.py                # self 六断言
python3 kunyuan_cli.py --with-demo    # 自检 + 资生演示
python3 examples/demo.py              # 演示：元种→化生→谱系→封印→篡改现形
python3 -m unittest discover -v       # 全量测试
```

## 六件套清单

1. `kunyuan_genesis.py` —— 资生引擎内核（元种注册/化生派生/谱系回溯/封印验签/safe_mode）
2. `test_kunyuan_genesis.py` —— 21 项测试（注册契约 4＋化生谱系 10＋封印安全 7）
3. `kunyuan_cli.py` —— CLI self 六断言 + demo
4. `examples/demo.py` —— 篡改现形演示
5. `tests/regression.md` —— 回归用例 R1–R3
6. `README.md` —— 本文件（含道统语义｜工程语义映射表）

## 保存价值与利用方案

**保存价值**：坤元把「万物资生」落为可验证的资生谱系结构——万物有源、化生有据、谱系可溯、篡改现形。它是太玄数理谱中「生成与传承」一环：太素管成分、太玄管数理、太乙管恒等，坤元管「从哪里来」；任何需要数据血缘、派生链审计、来源可信的场景都可复用。

**利用方案**：①数据血缘审计——把坤元的种/物/谱系结构套在数据集派生链上，来源可回溯、篡改可现形；②算子谱系管理——太玄谱系 17 仓的派生关系本身可用 KunYuanGenesis 建档；③作为评测招数库的「资生无据/循环无始」考题来源，反哺智能体评测。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is kunyuan?**
kunyuan · 坤元 (kunyuan) — 坤元·万物资生（至哉坤元）. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python3 kunyuan_genesis.py            # 内核冒烟自检
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
