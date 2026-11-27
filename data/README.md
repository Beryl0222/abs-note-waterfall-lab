# 数据说明

所有数据均为合成资料。每张表的首行为字段名。

逾期比例以该期有效报文中 late 的贷款余额除以全部贷款余额。正常时利息现金依次支付信托费、优先档当期利息、次级档到期及递延利息，再补准备金，余数归残余档。触发时，优先利息和信托费之后先补储备，有剩才与本金类一并支付优先档本金，次级利息递延。储备仅用于弥补优先费用和利息，不能同时拿去发次级款。在正常和触发情形，本金与回收可还优先本金，优先清偿后才能还次级本金。原期资金金额以到账截点所能合法归该池的实收确定。服务商更正可修订原期触发指标并重新解释原期款额的用途。超过截点的现金只进入下一可分配期一次。后期待分配资金优先留足仍有效的早期未付金额，原权利因更正失效、尚未拨出的款才可释放，已付的款和未得回执的付款继续占用。多付部分只列待追款，追回前不能计作可分配现金。后期计息以按更正口径实际还本后的经济本金为准，因收款不足尚未实付的本金保留应付，不提前减少计息基数。各分档内部用登记份额比例，保留到分，不可分余款按持有人代码排序自小补给。付款 issue 是独立托管承诺，只能消耗有资金覆盖的该权利人的应付，部分出款允许。

## tranches

- `series` 票据
- `deal` 信托池
- `rank` 优先顺位
- `opening` 期初票据本金
- `coupon` 每期利率
- `notes` 本档登记份额总数

## period_controls

- `period` 期号
- `cutoff` 现金截止 UTC
- `record` 登记截止 UTC
- `trigger_limit` 逾期触发比例，含端点
- `reserve_target` 最低储备
- `fixed_fee` 优先费用

## servicer

- `entry` 服务商批号
- `period` 应归属期
- `loan` 贷款
- `known` UTC 看见时点
- `state` current 或 late
- `loan_balance` 贷款本期结余
- `principal` 本金回款
- `interest` 利息回款
- `recovery` 核销资产回收
- `revises` 被替代记录

## receipts

- `id` 实际银行收款号
- `entry` 服务商批号
- `at` UTC 到账
- `kind` principal、interest 或 recovery
- `amount` 实际金额

## note_registry

- `trade` 登记事件
- `series` 票据档
- `from_holder` 转让方，开簿留空
- `holder` 受让方
- `trade_utc` 合意时间
- `registered` 完成交收登记时间，无则空
- `units` 登记份额

## payouts

- `id` 回执号
- `period` 支付期
- `series` 档别
- `holder` 权利人
- `kind` issue、paid 或 rejected
- `purpose` interest、principal 或 residual
- `at` UTC
- `instruction` 子指令
- `amount` 金额
