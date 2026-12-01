# 坤元回归用例

本文件记录坤元·万物资生引擎的回归用例。回归＝已修复或已定契约的行为，后续改动不得破坏。

## R1 封印面全谱系覆盖

封印（seal）覆盖元种、化生物与留痕全谱系：封印后私增元种、私化生、私改规则、私改谱系，verify 一律现形（ok=False 或 TamperError）。对应测试：TestSealAndSafeMode。

## R2 注册契约

元种是唯一无源起点：重名元种拒绝（DuplicateSeedError）；物名与种名同域不冲突；化生必须显式给出母体与规则，母体未登记即"资生无据"（UnbornError），无母体同样拒绝；以自身为母体即"循环无始"（CyclicBirthError）。对应测试：TestSeedContract、TestDeriveAndLineage。

## R3 化生留痕只增不覆盖

每次化生（含元种登记）追加一条留痕，append-only：留痕只增不减、顺序稳定、谱系回溯必终止于元种。对应测试：test_births_append_only、test_lineage_terminates_at_seed。
