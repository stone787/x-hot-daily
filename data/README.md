# 数据说明

都是 CSV（UTF-8 带 BOM），Excel、WPS、Numbers 直接打开就行。时间带时区：`picked_at` 是北京时间，`posted_at` 是 UTC。

## picks.csv：挑了哪些

每挑一条记一行。同一条帖子一天里不会挑两次。

| 字段 | 意思 |
|---|---|
| picked_at | 挑出来的时间 |
| day / time | 哪天、几点那一档 |
| kind | 哪一档：推荐 5 条（近 24 小时按浏览）、起飞榜（发出不到 6 小时、涨得最快）、当天总结；早期还有刷屏 5 条 |
| rank | 这一档里排第几 |
| post_id / url | 原帖 |
| title | 我自己写的一句话，不是原文 |
| age_hours | 挑的时候，原帖发出几个小时了 |
| fans_tier | 挑的时候作者粉丝在哪一档：1万以下、1万到10万、10万以上 |

原帖的浏览、赞、评论这些原始数字和作者资料，2026-12-11 起不再放进仓库，点链接去 X 上看。

## checks.csv：挑完之后怎么样了

挑完 6 小时、24 小时各回头拉一次数。拿 `post_id` + `picked_at` 跟 picks.csv 对上。

| 字段 | 意思 |
|---|---|
| target_hours | 计划几小时后看（6 或 24） |
| hours_after_pick | 实际是挑完多久看的 |
| growth | 那时候的浏览是挑的时候的几倍 |

## our_posts.csv：我自己号上发的

[@stonetrxx](https://x.com/stonetrxx) 发的帖子、引用、回帖，最新一次拉到的数（`as_of`）。没人看的也照样放着，拿来对照哪种写法有用。
`profile_clicks` 是点进主页的次数，只有部分帖子有。

## notes.csv：我写的话

每一档的开头、23 点总结的全文。

## 怎么用

- 想看「什么样的帖子挑完还会接着涨」：picks.csv 和 checks.csv 按 `post_id` 连起来，看 `growth` 跟 `age_hours`、`fans_tier`、`time` 的关系
- 跑一下现成的：`python3 tools/summary.py`（只用 Python 标准库）
