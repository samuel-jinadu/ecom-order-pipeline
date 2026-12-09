# Data Profile Report

```text
PROFILE REPORT
============================================================
folder: /home/samuel/practice/databricks/ecom-order-pipeline/data
tables: 9
generated: 2026-12-09T22:44:44
runtime: 185.241s

== olist_customers_dataset.csv (rows=99441, cols=5) [22.848s]
col | dtype | sem | card | null% | distinct%
------------------------------------------------------------------------
customer_id | str | id-like | high | 0.00% | 100.00%
  coerce parsed=100.00% curr=0.00% sampled
  cat levels=99441 top1=0.00% top5=0.01% singletons=100.00% rareRows=100.00%
    top 06b8999e2fba1a1fbc88172c00ba8bc7:1, 18955e83d337fd6b2def6b18a428ac77:1, 4e7b3e00288586ebd08712fdd0374a03:1, b2b6027bc5c5109e529d4dc6358b12c3:1, 4f2d8ab171c80ec8364f7c12e35b23ad:1
    hist 1:99441 2:0 3-5:0 6-10:0 11-20:0 21-50:0 51-100:0 101+:0
  hc len(p50/p90/p95/p99)=32/32/32/32
    pref a51:45, 369:43, 839:42, ac9:41, b08:40
    patt digitsonly:0 alphaonly:0 alnumonly:99441 containsspace:0 containspunctorother:0
customer_unique_id | str | id-like | high | 0.00% | 96.64%
  coerce parsed=100.00% curr=0.00% sampled
  cat levels=96096 top1=0.02% top5=0.05% singletons=96.88% rareRows=93.62%
    top 8d50f5eadf50201ccdcedfb9e2ac8455:17, 3e43e6105506432c953e165fb2acf44c:9, 1b6c7548a2a1f9037c1fd3ddfed95f33:7, 6469f99c1f9dfae7733b25662e7f1782:7, ca77025e7201e3b30c44b472ff346268:7
    hist 1:93099 2:2745 3-5:241 6-10:10 11-20:1 21-50:0 51-100:0 101+:0
  hc len(p50/p90/p95/p99)=32/32/32/32
    pref 8d5:48, cd0:44, cef:43, d38:42, 150:42
    patt digitsonly:0 alphaonly:0 alnumonly:99441 containsspace:0 containspunctorother:0
customer_zip_code_prefix | int64 | numeric | med | 0.00% | 15.08%
  num 1e+03..1e+05  mean=3.51e+04  p50=2.44e+04  p95=9.06e+04  shape=skewed_right (skew=0.779)
customer_city | str | text | med | 0.00% | 4.14%
  cat levels=4119 top1=15.63% top5=29.01% singletons=27.77% rareRows=1.15%
    top sao paulo:15540, rio de janeiro:6882, belo horizonte:2773, brasilia:2131, curitiba:1521
    hist 1:1144 2:658 3-5:902 6-10:531 11-20:357 21-50:258 51-100:130 101+:139
  hc len(p50/p90/p95/p99)=9/15/19/22
    pref sao:20988, rio:7715, bel:3377, san:3249, cam:2732
    patt digitsonly:0 alphaonly:47762 alnumonly:47762 containsspace:51455 containspunctorother:224
customer_state | str | categorical | low | 0.00% | 0.03%
  coerce parsed=0.00% curr=5.54% sampled
  cat levels=27 top1=41.98% top5=77.18% singletons=0.00% rareRows=0.00%
    top SP:41746, RJ:12852, MG:11635, RS:5466, PR:5045
    hist 1:0 2:0 3-5:0 6-10:0 11-20:0 21-50:1 51-100:2 101+:24

-- Column Relationships --
Conditional Ranges:
  customer_zip_code_prefix by customer_state:
    BA: 4e+04..4.9e+04 (mean=4.41e+04)
    CE: 6e+04..6.4e+04 (mean=6.16e+04)
    DF: 7e+04..7.34e+04 (mean=7.17e+04)
    ES: 2.9e+04..3e+04 (mean=2.93e+04)
    GO: 7.28e+04..7.67e+04 (mean=7.5e+04)

== olist_geolocation_dataset.csv (rows=1000163, cols=5) [21.591s]
col | dtype | sem | card | null% | distinct%
------------------------------------------------------------------------
geolocation_zip_code_prefix | int64 | numeric | med | 0.00% | 1.90%
  num 1e+03..1e+05  mean=3.66e+04  p50=2.65e+04  p95=9.18e+04  shape=bimodal (skew=0.698)
geolocation_lat | float64 | numeric | high | 0.00% | 71.73%
  num -36.6054..45.0659  mean=-21.1762  p50=-22.9194  p95=-7.67394  shape=skewed_right (skew=1.558)
geolocation_lng | float64 | numeric | high | 0.00% | 71.75%
  num -101.467..121.105  mean=-46.3905  p50=-46.6379  p95=-38.5044  shape=heavy_tailed (skew=0.135)
geolocation_city | str | text | low | 0.00% | 0.80%
  hc len(p50/p90/p95/p99)=9/16/20/22 sampled
    pref sao:36487, rio:14334, bel:6871, são:6703, san:6613
    patt digitsonly:0 alphaonly:87443 alnumonly:87443 containsspace:106755 containspunctorother:5802
geolocation_state | str | categorical | low | 0.00% | 0.00%
  coerce parsed=0.00% curr=6.34% sampled
  cat levels=27 top1=40.38% top5=77.17% singletons=0.00% rareRows=0.00% sampled
    top SP:80769, MG:25328, RJ:24297, RS:12499, PR:11441
    hist 1:0 2:0 3-5:0 6-10:0 11-20:0 21-50:0 51-100:0 101+:27

-- Column Relationships --
Conditional Ranges:
  geolocation_zip_code_prefix by geolocation_state:
    BA: 4e+04..4.9e+04 (mean=4.43e+04)
    CE: 6e+04..6.4e+04 (mean=6.16e+04)
    DF: 7e+04..7.34e+04 (mean=7.16e+04)
    ES: 2.9e+04..3e+04 (mean=2.93e+04)
    GO: 7.28e+04..7.67e+04 (mean=7.5e+04)

== olist_order_items_dataset.csv (rows=112650, cols=7) [24.047s]
col | dtype | sem | card | null% | distinct%
------------------------------------------------------------------------
order_id | str | numeric | high | 0.00% | 87.59%
  num 3.36e+07..9.420e+27  mean=1.083e+25  p50=4.759e+19  p95=8.695e+23  shape=empty
  coerce parsed=100.00% curr=0.00% sampled
  cat levels=98666 top1=0.02% top5=0.08% singletons=90.06% rareRows=78.88%
    top 8272b63d03f5f79c56e9e4120aec44ef:21, 1b15974a0141d54e36626dca3fdc731a:20, ab14fdcfbe524636d65ee38360e22ce8:20, 428a2f660dc84138d969ccd69a0ab6d5:15, 9ef13efd6949e4573a18964dd1bbe7f5:15
    hist 1:88863 2:7516 3-5:2031 6-10:239 11-20:16 21-50:1 51-100:0 101+:0
  hc len(p50/p90/p95/p99)=32/32/32/32
    pref 2f7:54, 438:53, 73c:52, 827:52, 9bd:52
    patt digitsonly:0 alphaonly:0 alnumonly:112650 containsspace:0 containspunctorother:0
order_item_id | int64 | categorical | low | 0.00% | 0.02%
  num 1..21  mean=1.19783  p50=1  p95=2
  cat levels=21 top1=87.59% top5=99.58% singletons=4.76% rareRows=0.00%
    top 1:98666, 2:9803, 3:2287, 4:965, 5:460
    hist 1:1 2:0 3-5:6 6-10:2 11-20:2 21-50:3 51-100:1 101+:6
product_id | str | numeric | high | 0.00% | 29.25%
  num 4.656e+09..7.126e+28  mean=2.162e+25  p50=5.108e+19  p95=9.707e+23  shape=empty
  coerce parsed=100.00% curr=0.00% sampled
  cat levels=32951 top1=0.47% top5=2.02% singletons=54.98% rareRows=16.08%
    top aca2eb7d00ea1a7b8ebd4e68314663af:527, 99a4788cb24856965c36a24e339b6058:488, 422879e10f46682990de24d770e7f83d:484, 389d119b48cf3043d311335e499d9c6b:392, 368c6c730842d78016ad823897a372db:388
    hist 1:18117 2:5817 3-5:5179 6-10:2170 11-20:1006 21-50:492 51-100:113 101+:57
  hc len(p50/p90/p95/p99)=32/32/32/32
    pref aca:546, 99a:516, 422:502, 389:421, 368:413
    patt digitsonly:0 alphaonly:0 alnumonly:112650 containsspace:0 containspunctorother:0
seller_id | str | numeric | med | 0.00% | 2.75%
  num 4.242e+09..9.600e+26  mean=2.014e+24  p50=7.671e+19  p95=8.322e+23  shape=empty
  coerce parsed=100.00% curr=0.00% sampled
  cat levels=3095 top1=1.80% top5=8.24% singletons=16.45% rareRows=0.45%
    top 6560211a19b47992c3666cc44a7e94c0:2033, 4a3ca9315b744ce9f8e9374361493884:1987, 1f50f920176fa81dab994f9023523100:1931, cc419e0650a3c5ba77189a1882b7556a:1775, da8622b14eb17ae2831f4ac5b9dab84a:1551
    hist 1:509 2:328 3-5:506 6-10:441 11-20:441 21-50:408 51-100:226 101+:236
shipping_limit_date | str | date-like | high | 0.00% | 82.84%
  cat levels=93318 top1=0.02% top5=0.08% singletons=85.55% rareRows=70.87%
    top 2018-03-01 02:50:48:21, 2017-07-21 18:25:23:21, 2017-08-30 14:30:23:20, 2017-11-30 10:30:51:15, 2017-12-21 02:30:41:15
    hist 1:79836 2:10139 3-5:3038 6-10:286 11-20:17 21-50:2 51-100:0 101+:0
  date parse=100.00% range=2016-09-19T00:15:34..2020-04-09T22:35:08
    years 2016:370 2017:49765 2018:62511 2020:4
    ym_top 2018-08:8815 2018-05:8765 2018-03:8759 2017-12:7726 2018-04:7637 2018-01:7492 2018-02:7375 2017-11:7355 2018-06:6897 2018-07:6672
  hc len(p50/p90/p95/p99)=19/19/19/19
    pref 201:112646, 202:4
    patt digitsonly:0 alphaonly:0 alnumonly:0 containsspace:112650 containspunctorother:0
price | float64 | numeric | med | 0.00% | 5.30%
  num 0.85..6.74e+03  mean=120.654  p50=74.99  p95=349.9  shape=skewed_right (skew=7.923)
freight_value | float64 | numeric | med | 0.00% | 6.21%
  num 0..409.68  mean=19.9903  p50=16.26  p95=45.12  shape=skewed_right (skew=5.64)

-- Column Relationships --
Conditional Ranges:
  price by order_item_id:
    1: 0.85..6.74e+03 (mean=125.964)
    2: 0.85..2.3e+03 (mean=85.4561)
    3: 1.2..1.79e+03 (mean=78.0045)
    4: 1.2..1.79e+03 (mean=77.2432)
    5: 1.2..1.68e+03 (mean=75.562)

== olist_order_payments_dataset.csv (rows=103886, cols=5) [9.773s]
col | dtype | sem | card | null% | distinct%
------------------------------------------------------------------------
order_id | str | id-like | high | 0.00% | 95.72%
  coerce parsed=100.00% curr=0.00% sampled
  cat levels=99440 top1=0.03% top5=0.11% singletons=97.02% rareRows=92.87%
    top fa65dad1b0e818e3ccc5cb0e39231352:29, ccf804e764ed5650cd8759557269dc13:26, 285c2e15bebd4ac83635ccc563dc71f4:22, 895ab968e7bb0d5659d16cd74cd1650c:21, ee9ca989fc93ba09a6eddc250ce01742:19
    hist 1:96479 2:2382 3-5:461 6-10:89 11-20:25 21-50:4 51-100:0 101+:0
  hc len(p50/p90/p95/p99)=32/32/32/32
    pref fa6:56, ccf:55, 9c9:47, 96c:46, d74:46
    patt digitsonly:0 alphaonly:0 alnumonly:103886 containsspace:0 containspunctorother:0
payment_sequential | int64 | categorical | low | 0.00% | 0.03%
  num 1..29  mean=1.09268  p50=1  p95=1
  cat levels=29 top1=95.64% top5=99.56% singletons=10.34% rareRows=0.00%
    top 1:99360, 2:3039, 3:581, 4:278, 5:170
    hist 1:3 2:4 3-5:3 6-10:6 11-20:1 21-50:4 51-100:2 101+:6
payment_type | str | categorical | low | 0.00% | 0.00%
  cat levels=5 top1=73.92% top5=100.00% singletons=0.00% rareRows=0.00%
    top credit_card:76795, boleto:19784, voucher:5775, debit_card:1529, not_defined:3
    hist 1:0 2:0 3-5:1 6-10:0 11-20:0 21-50:0 51-100:0 101+:4
payment_installments | int64 | categorical | low | 0.00% | 0.02%
  num 0..24  mean=2.85335  p50=1  p95=10
  cat levels=24 top1=50.58% top5=84.56% singletons=8.33% rareRows=0.00%
    top 1:52546, 2:12413, 3:10461, 4:7098, 10:5328
    hist 1:2 2:1 3-5:2 6-10:1 11-20:4 21-50:2 51-100:1 101+:11
payment_value | float64 | numeric | high | 0.00% | 27.99%
  num 0..1.37e+04  mean=154.1  p50=100  p95=437.635  shape=skewed_right (skew=9.254)

-- Column Relationships --
Associations:
  payment_sequential ~ payment_type (V=0.40 moderate)
    "1" -> "credit_card" (77%)
    "2" -> "voucher" (88%)
    "3" -> "voucher" (100%)
Conditional Ranges:
  payment_value by payment_sequential:
    1: 0..1.37e+04 (mean=158.337)
    2: 0.01..1.52e+03 (mean=79.1018)
    3: 0..479.17 (mean=30.4177)
    4: 0..486.55 (mean=23.2654)
    5: 0.1..300 (mean=23.8959)
  payment_value by payment_type:
    boleto: 11.62..7.27e+03 (mean=145.034)
    credit_card: 0.01..1.37e+04 (mean=163.319)
    debit_card: 13.38..4.45e+03 (mean=142.57)
    voucher: 0..3.18e+03 (mean=65.7034)
  payment_value by payment_installments:
    1: 0..1.37e+04 (mean=112.42)
    2: 20.03..2.44e+03 (mean=127.228)
    3: 30..3.26e+03 (mean=142.539)
    4: 40..3.13e+03 (mean=163.977)
    5: 49.99..4.81e+03 (mean=183.465)

== olist_order_reviews_dataset.csv (rows=99224, cols=7) [36.002s]
col | dtype | sem | card | null% | distinct%
------------------------------------------------------------------------
review_id | str | id-like | high | 0.00% | 99.18%
  coerce parsed=100.00% curr=0.00% sampled
  cat levels=98410 top1=0.00% top5=0.02% singletons=99.20% rareRows=98.38%
    top c444278834184f72b1484dfe47de7f97:3, 308316408775d1600dad81bd3184556d:3, 2d6ac45f859465b5c185274a1c929637:3, 3415c9f764e478409e8e0660ae816dd2:3, 4219a80ab469e3fc9901437b73da3f75:3
    hist 1:97621 2:764 3-5:25 6-10:0 11-20:0 21-50:0 51-100:0 101+:0
  hc len(p50/p90/p95/p99)=32/32/32/32
    pref 339:47, 0cf:45, 5fd:43, 63f:42, 699:41
    patt digitsonly:0 alphaonly:0 alnumonly:99224 containsspace:0 containspunctorother:0
order_id | str | id-like | high | 0.00% | 99.44%
  coerce parsed=100.00% curr=0.00% sampled
  cat levels=98673 top1=0.00% top5=0.01% singletons=99.45% rareRows=98.89%
    top c88b1d1b157a9999ce368f218a407141:3, df56136b8031ecd28e200bb18e6ddb2e:3, 03c939fd7fd3b38f8485a0f95798f1f6:3, 8e17072ec97ce29f0e1f111e598b0c85:3, cf73e2cb1f4a9480ed70c154da3d954a:2
    hist 1:98126 2:543 3-5:4 6-10:0 11-20:0 21-50:0 51-100:0 101+:0
  hc len(p50/p90/p95/p99)=32/32/32/32
    pref 9c9:44, 96c:42, 774:41, 793:40, 2f7:40
    patt digitsonly:0 alphaonly:0 alnumonly:99224 containsspace:0 containspunctorother:0
review_score | int64 | categorical | low | 0.00% | 0.01%
  num 1..5  mean=4.08642  p50=5  p95=5
  cat levels=5 top1=57.78% top5=100.00% singletons=0.00% rareRows=0.00%
    top 5:57328, 4:19142, 1:11424, 3:8179, 2:3151
    hist 1:0 2:0 3-5:0 6-10:0 11-20:0 21-50:0 51-100:0 101+:5
review_comment_title | str | text | med | 88.34% | 4.56%
  cat levels=4527 top1=3.66% top5=13.65% singletons=83.12% rareRows=32.53%
    top Recomendo:423, recomendo:345, Bom:293, super recomendo:270, Excelente:248
    hist 1:3763 2:323 3-5:247 6-10:90 11-20:43 21-50:36 51-100:12 101+:13
  hc len(p50/p90/p95/p99)=10/21/24/25
    pref Óti:806, Rec:765, Mui:624, Pro:598, Exc:546
    patt digitsonly:307 alphaonly:3146 alnumonly:3458 containsspace:7181 containspunctorother:929
review_comment_message | str | text | high | 58.70% | 36.44%
  cat levels=36159 top1=0.56% top5=1.83% singletons=96.73% rareRows=85.36%
    top Muito bom:230, Bom:189, muito bom:122, bom:107, Recomendo:100
    hist 1:34977 2:694 3-5:312 6-10:90 11-20:51 21-50:20 51-100:11 101+:4
  hc len(p50/p90/p95/p99)=53/161/192/200
    pref Pro:3566, O p:2015, Rec:1930, Mui:1590, Ent:1502
    patt digitsonly:28 alphaonly:1555 alnumonly:1587 containsspace:38799 containspunctorother:591
review_creation_date | str | date-like | low | 0.00% | 0.64%
  date parse=100.00% range=2016-10-02T00:00:00..2018-08-31T00:00:00
    years 2016:325 2017:42735 2018:56164
    ym_top 2018-08:8987 2017-12:7982 2018-03:7803 2018-05:7458 2018-04:7287 2018-06:6715 2018-01:6179 2018-02:6101 2018-07:5634 2017-11:4786
review_answer_timestamp | str | date-like | high | 0.00% | 99.02%
  cat levels=98248 top1=0.00% top5=0.02% singletons=99.04% rareRows=98.06%
    top 2017-06-15 23:21:05:4, 2017-02-14 13:58:48:3, 2017-09-11 09:58:09:3, 2018-04-07 21:13:05:3, 2018-07-31 23:11:57:3
    hist 1:97303 2:915 3-5:30 6-10:0 11-20:0 21-50:0 51-100:0 101+:0
  date parse=100.00% range=2016-10-07T18:32:28..2018-10-29T12:27:35
    years 2016:311 2017:42070 2018:56843
    ym_top 2018-08:8816 2017-12:7794 2018-03:7656 2018-04:7619 2018-05:7518 2018-06:6366 2018-01:6273 2018-02:6096 2018-07:5831 2017-11:4632
  hc len(p50/p90/p95/p99)=19/19/19/19
    pref 201:99224
    patt digitsonly:0 alphaonly:0 alnumonly:0 containsspace:99224 containspunctorother:0

== olist_orders_dataset.csv (rows=99441, cols=8) [24.732s]
col | dtype | sem | card | null% | distinct%
------------------------------------------------------------------------
order_id | str | id-like | high | 0.00% | 100.00%
  coerce parsed=100.00% curr=0.00% sampled
  cat levels=99441 top1=0.00% top5=0.01% singletons=100.00% rareRows=100.00%
    top e481f51cbdc54678b7cc49136f2d6af7:1, 53cdb2fc8bc7dce0b6741e2150273451:1, 47770eb9100c2d0c44946d9cf07ec65d:1, 949d5b44dbf5de918fe9c16f97b45f8a:1, ad21c59c0840e6cb83a9ceb5573f8159:1
    hist 1:99441 2:0 3-5:0 6-10:0 11-20:0 21-50:0 51-100:0 101+:0
  hc len(p50/p90/p95/p99)=32/32/32/32
    pref 9c9:44, 96c:42, 774:41, 48a:40, 2f7:40
    patt digitsonly:0 alphaonly:0 alnumonly:99441 containsspace:0 containspunctorother:0
customer_id | str | id-like | high | 0.00% | 100.00%
  coerce parsed=100.00% curr=0.00% sampled
  cat levels=99441 top1=0.00% top5=0.01% singletons=100.00% rareRows=100.00%
    top 9ef432eb6251297304e76186b10a928d:1, b0830fb4747a6c6d20dea0b8c802d7ef:1, 41ce2a54c0b03bf3443c3d931a367089:1, f88197465ea7920adcdbec7375364d82:1, 8ab97904e6daea8866dbdbc4fb7aad2c:1
    hist 1:99441 2:0 3-5:0 6-10:0 11-20:0 21-50:0 51-100:0 101+:0
  hc len(p50/p90/p95/p99)=32/32/32/32
    pref a51:45, 369:43, 839:42, ac9:41, b08:40
    patt digitsonly:0 alphaonly:0 alnumonly:99441 containsspace:0 containspunctorother:0
order_status | str | categorical | low | 0.00% | 0.01%
  cat levels=8 top1=97.02% top5=99.69% singletons=0.00% rareRows=0.00%
    top delivered:96478, shipped:1107, canceled:625, unavailable:609, invoiced:314
    hist 1:0 2:1 3-5:1 6-10:0 11-20:0 21-50:0 51-100:0 101+:6
order_purchase_timestamp | str | date-like | high | 0.00% | 99.43%
  cat levels=98875 top1=0.00% top5=0.02% singletons=99.44% rareRows=98.87%
    top 2018-03-31 15:08:21:3, 2017-11-20 10:59:08:3, 2018-08-02 12:06:09:3, 2018-08-02 12:05:26:3, 2018-02-19 15:37:47:3
    hist 1:98319 2:546 3-5:10 6-10:0 11-20:0 21-50:0 51-100:0 101+:0
  date parse=100.00% range=2016-09-04T21:15:19..2018-10-17T17:30:18
    years 2016:329 2017:45101 2018:54011
    ym_top 2017-11:7544 2018-01:7269 2018-03:7211 2018-04:6939 2018-05:6873 2018-02:6728 2018-08:6512 2018-07:6292 2018-06:6167 2017-12:5673
  hc len(p50/p90/p95/p99)=19/19/19/19
    pref 201:99441
    patt digitsonly:0 alphaonly:0 alnumonly:0 containsspace:99441 containspunctorother:0
order_approved_at | str | date-like | high | 0.16% | 91.24%
  cat levels=90733 top1=0.01% top5=0.04% singletons=92.24% rareRows=84.29%
    top 2018-02-27 04:31:10:9, 2017-11-07 07:30:38:7, 2018-02-06 05:31:52:7, 2018-07-05 16:33:01:7, 2017-11-07 07:30:29:7
    hist 1:83688 2:5951 3-5:1059 6-10:35 11-20:0 21-50:0 51-100:0 101+:0
  date parse=100.00% range=2016-09-15T12:16:38..2018-09-03T17:40:06
    years 2016:322 2017:44973 2018:53986
    ym_top 2017-11:7395 2018-03:7288 2018-01:7187 2018-05:7066 2018-04:6778 2018-02:6706 2018-08:6620 2018-07:6176 2018-06:6164 2017-12:5832
  hc len(p50/p90/p95/p99)=19/19/19/19
    pref 201:99281
    patt digitsonly:0 alphaonly:0 alnumonly:0 containsspace:99281 containspunctorother:0
order_delivered_carrier_date | str | date-like | high | 1.79% | 81.47%
  cat levels=81018 top1=0.05% top5=0.14% singletons=87.54% rareRows=72.63%
    top 2018-05-09 15:48:00:47, 2018-05-10 18:29:00:32, 2018-05-07 12:31:00:21, 2018-07-24 16:07:00:16, 2018-05-02 15:15:00:16
    hist 1:70926 2:6954 3-5:2689 6-10:411 11-20:35 21-50:3 51-100:0 101+:0
  date parse=100.00% range=2016-10-08T10:34:01..2018-09-11T19:48:28
    years 2016:281 2017:43328 2018:54049
    ym_top 2018-03:7178 2018-01:7059 2018-08:7058 2018-04:7002 2018-05:6981 2017-11:6637 2018-02:6605 2018-06:6108 2017-12:6081 2018-07:6055
  hc len(p50/p90/p95/p99)=19/19/19/19
    pref 201:97658
    patt digitsonly:0 alphaonly:0 alnumonly:0 containsspace:97658 containspunctorother:0
order_delivered_customer_date | str | date-like | high | 2.98% | 96.20%
  cat levels=95664 top1=0.00% top5=0.02% singletons=99.16% rareRows=98.32%
    top 2018-05-14 20:02:44:3, 2016-10-27 17:32:07:3, 2018-05-08 23:38:46:3, 2018-07-24 21:36:42:3, 2017-12-02 00:26:45:3
    hist 1:94860 2:796 3-5:8 6-10:0 11-20:0 21-50:0 51-100:0 101+:0
  date parse=100.00% range=2016-10-11T13:46:32..2018-10-17T13:22:46
    years 2016:272 2017:40930 2018:55274
    ym_top 2018-08:8314 2018-04:7850 2017-12:7205 2018-05:7111 2018-06:6829 2018-03:6825 2018-01:6597 2018-02:5850 2018-07:5839 2017-11:4670
  hc len(p50/p90/p95/p99)=19/19/19/19
    pref 201:96476
    patt digitsonly:0 alphaonly:0 alnumonly:0 containsspace:96476 containspunctorother:0
order_estimated_delivery_date | str | date-like | low | 0.00% | 0.46%
  date parse=100.00% range=2016-09-30T00:00:00..2018-11-12T00:00:00
    years 2016:326 2017:40317 2018:58798
    ym_top 2018-08:9400 2018-03:8779 2018-05:8008 2017-12:7318 2018-07:7210 2018-04:6766 2018-02:6304 2018-01:5607 2017-11:4705 2018-06:4660

== olist_products_dataset.csv (rows=32951, cols=9) [9.738s]
col | dtype | sem | card | null% | distinct%
------------------------------------------------------------------------
product_id | str | id-like | high | 0.00% | 100.00%
  coerce parsed=100.00% curr=0.00% sampled
  cat levels=32951 top1=0.00% top5=0.02% singletons=100.00% rareRows=100.00%
    top 1e9e8ef04dbcff4541ed26657ea517e5:1, 3aa071139cb16b67ca9e5dea641aaa2f:1, 96bd76ec8810374ed1b65e291975717f:1, cef67bcfe19066a932b7673e239eb23d:1, 9dc1a7de274444849c219cff195d0b71:1
    hist 1:32951 2:0 3-5:0 6-10:0 11-20:0 21-50:0 51-100:0 101+:0
  hc len(p50/p90/p95/p99)=32/32/32/32
    pref acd:22, b80:21, 28e:20, 060:20, 793:19
    patt digitsonly:0 alphaonly:0 alnumonly:32951 containsspace:0 containspunctorother:0
product_category_name | str | text | low | 1.85% | 0.22%
  hc len(p50/p90/p95/p99)=15/22/27/33
    pref mov:3271, cam:3029, esp:2867, bel:2444, uti:2335
    patt digitsonly:0 alphaonly:8670 alnumonly:8670 containsspace:0 containspunctorother:23671
product_name_lenght | float64 | numeric | low | 1.85% | 0.20%
  num 5..76  mean=48.4769  p50=51  p95=60  shape=skewed_left (skew=-0.903)
product_description_lenght | float64 | numeric | med | 1.85% | 8.98%
  num 4..3.99e+03  mean=771.495  p50=595  p95=2.06e+03  shape=skewed_right (skew=1.962)
product_photos_qty | float64 | categorical | low | 1.85% | 0.06%
  num 1..20  mean=2.18899  p50=1  p95=6
  cat levels=19 top1=50.98% top5=94.38% singletons=10.53% rareRows=0.01%
    top 1.0:16489, 2.0:6263, 3.0:3860, 4.0:2428, 5.0:1484
    hist 1:2 2:1 3-5:1 6-10:3 11-20:0 21-50:2 51-100:1 101+:9
product_weight_g | float64 | numeric | med | 0.01% | 6.69%
  num 0..4.04e+04  mean=2.28e+03  p50=700  p95=1.08e+04  shape=skewed_right (skew=3.605)
product_length_cm | float64 | numeric | low | 0.01% | 0.30%
  num 7..105  mean=30.8151  p50=25  p95=65  shape=skewed_right (skew=1.75)
product_height_cm | float64 | numeric | low | 0.01% | 0.31%
  num 2..105  mean=16.9377  p50=13  p95=44  shape=skewed_right (skew=2.14)
product_width_cm | float64 | numeric | low | 0.01% | 0.29%
  num 6..118  mean=23.1967  p50=20  p95=47  shape=skewed_right (skew=1.671)

-- Column Relationships --
Correlations:
  product_weight_g ~ product_height_cm (r=0.56)
  product_length_cm ~ product_width_cm (r=0.54)
  product_weight_g ~ product_width_cm (r=0.53)
Conditional Ranges:
  product_description_lenght by product_category_name:
    automotivo: 40..3.99e+03 (mean=813.741)
    bebes: 4..3.92e+03 (mean=824.261)
    beleza_saude: 48..3.96e+03 (mean=1.14e+03)
    brinquedos: 20..3.92e+03 (mean=686.315)
    cama_mesa_banho: 58..3.86e+03 (mean=464.483)
  product_weight_g by product_category_name:
    automotivo: 50..3e+04 (mean=2.65e+03)
    bebes: 50..3e+04 (mean=3.66e+03)
    beleza_saude: 50..3e+04 (mean=1.43e+03)
    brinquedos: 50..3e+04 (mean=1.87e+03)
    cama_mesa_banho: 0..4.04e+04 (mean=2.46e+03)
  product_length_cm by product_category_name:
    automotivo: 14..105 (mean=34.05)
    bebes: 14..102 (mean=37.1471)
    beleza_saude: 11..98 (mean=23.8007)
    brinquedos: 12..105 (mean=31.7548)
    cama_mesa_banho: 12..105 (mean=36.7742)
  product_height_cm by product_category_name:
    automotivo: 2..86 (mean=16.2416)
    bebes: 2..97 (mean=21.6176)
    beleza_saude: 2..105 (mean=15.7124)
    brinquedos: 2..82 (mean=20.7229)
    cama_mesa_banho: 2..93 (mean=14.0911)
  product_width_cm by product_category_name:
    automotivo: 9..80 (mean=23.3821)
    bebes: 8..84 (mean=28.7179)
    beleza_saude: 7..105 (mean=17.9975)
    brinquedos: 9..104 (mean=24.9263)
    cama_mesa_banho: 7..118 (mean=30.59)

== olist_sellers_dataset.csv (rows=3095, cols=4) [3.151s]
col | dtype | sem | card | null% | distinct%
------------------------------------------------------------------------
seller_id | str | id-like | high | 0.00% | 100.00%
  coerce parsed=100.00% curr=0.00%
  cat levels=3095 top1=0.03% top5=0.16% singletons=100.00% rareRows=100.00%
    top 3442f8959a84dea7ee197c632cb2df15:1, d1b65fc7debc3361ea86b5f14c68d2e2:1, ce3ad9de960102d0677a81f5d0bb7b2d:1, c0f3eea2e14555b6faeea3dd58c1b1c3:1, 51a04a8a6bdcb23deccc82b0b80742cf:1
    hist 1:3095 2:0 3-5:0 6-10:0 11-20:0 21-50:0 51-100:0 101+:0
  hc len(p50/p90/p95/p99)=32/32/32/32
    pref bba:5, e88:5, 850:5, c84:5, 768:4
    patt digitsonly:0 alphaonly:0 alnumonly:3095 containsspace:0 containspunctorother:0
seller_zip_code_prefix | int64 | numeric | high | 0.00% | 72.57%
  num 1e+03..9.97e+04  mean=3.23e+04  p50=1.49e+04  p95=8.93e+04  shape=bimodal (skew=0.916)
seller_city | str | text | med | 0.00% | 19.74%
  cat levels=611 top1=22.42% top5=33.51% singletons=55.97% rareRows=11.05%
    top sao paulo:694, curitiba:127, rio de janeiro:96, belo horizonte:68, ribeirao preto:52
    hist 1:342 2:87 3-5:93 6-10:47 11-20:22 21-50:15 51-100:3 101+:2
  hc len(p50/p90/p95/p99)=9/15/19/21
    pref sao:879, cur:129, rio:123, san:103, bel:71
    patt digitsonly:1 alphaonly:1455 alnumonly:1456 containsspace:1634 containspunctorother:5
seller_state | str | categorical | low | 0.00% | 0.74%
  cat levels=23 top1=59.74% top5=90.57% singletons=21.74% rareRows=0.16%
    top SP:1849, PR:349, MG:244, SC:190, RJ:171
    hist 1:5 2:2 3-5:3 6-10:2 11-20:2 21-50:3 51-100:0 101+:6

-- Column Relationships --
Conditional Ranges:
  seller_zip_code_prefix by seller_state:
    MG: 3.01e+04..3.98e+04 (mean=3.48e+04)
    PR: 8e+04..8.79e+04 (mean=8.41e+04)
    RJ: 2e+04..2.9e+04 (mean=2.37e+04)
    RS: 9e+04..9.97e+04 (mean=9.45e+04)
    SC: 8.8e+04..8.99e+04 (mean=8.88e+04)

== product_category_name_translation.csv (rows=71, cols=2) [0.325s]
col | dtype | sem | card | null% | distinct%
------------------------------------------------------------------------
product_category_name | str | id-like | med | 0.00% | 100.00%
  cat levels=71 top1=1.41% top5=7.04% singletons=100.00% rareRows=100.00%
    top beleza_saude:1, informatica_acessorios:1, automotivo:1, cama_mesa_banho:1, moveis_decoracao:1
    hist 1:71 2:0 3-5:0 6-10:0 11-20:0 21-50:0 51-100:0 101+:0
  hc len(p50/p90/p95/p99)=16/29/32.5/37.6
    pref fas:7, mov:6, con:6, ele:4, art:4
    patt digitsonly:0 alphaonly:17 alnumonly:17 containsspace:0 containspunctorother:54
product_category_name_english | str | id-like | med | 0.00% | 100.00%
  cat levels=71 top1=1.41% top5=7.04% singletons=100.00% rareRows=100.00%
    top health_beauty:1, computers_accessories:1, auto:1, bed_bath_table:1, furniture_decor:1
    hist 1:71 2:0 3-5:0 6-10:0 11-20:0 21-50:0 51-100:0 101+:0
  hc len(p50/p90/p95/p99)=15/25/30.5/37.6
    pref fas:7, hom:5, fur:4, con:4, boo:3
    patt digitsonly:0 alphaonly:15 alnumonly:15 containsspace:0 containspunctorother:56

============================================================
CROSS-TABLE RELATIONSHIPS
============================================================

Primary Key Candidates:
  olist_customers_dataset.csv: customer_id, customer_unique_id
  olist_order_payments_dataset.csv: order_id
  olist_order_reviews_dataset.csv: review_id, order_id, review_answer_timestamp
  olist_orders_dataset.csv: order_id, customer_id, order_purchase_timestamp
  olist_products_dataset.csv: product_id
  olist_sellers_dataset.csv: seller_id
  product_category_name_translation.csv: product_category_name, product_category_name_english

Foreign Key Hints:
  olist_customers_dataset.csv.customer_id -> olist_orders_dataset.csv.customer_id (confidence=1.00, evidence=both)
  olist_order_items_dataset.csv.order_id -> olist_order_payments_dataset.csv.order_id (confidence=1.00, evidence=both)
  olist_order_items_dataset.csv.order_id -> olist_order_reviews_dataset.csv.order_id (confidence=1.00, evidence=both)
  olist_order_items_dataset.csv.order_id -> olist_orders_dataset.csv.order_id (confidence=1.00, evidence=both)
  olist_order_items_dataset.csv.product_id -> olist_products_dataset.csv.product_id (confidence=1.00, evidence=both)
  olist_order_items_dataset.csv.seller_id -> olist_sellers_dataset.csv.seller_id (confidence=1.00, evidence=both)
  olist_order_payments_dataset.csv.order_id -> olist_order_reviews_dataset.csv.order_id (confidence=1.00, evidence=both)
  olist_order_payments_dataset.csv.order_id -> olist_orders_dataset.csv.order_id (confidence=1.00, evidence=both)
  olist_order_reviews_dataset.csv.order_id -> olist_order_payments_dataset.csv.order_id (confidence=1.00, evidence=both)
  olist_order_reviews_dataset.csv.order_id -> olist_orders_dataset.csv.order_id (confidence=1.00, evidence=both)
  olist_orders_dataset.csv.order_id -> olist_order_payments_dataset.csv.order_id (confidence=1.00, evidence=both)
  olist_orders_dataset.csv.order_id -> olist_order_reviews_dataset.csv.order_id (confidence=1.00, evidence=both)
  olist_orders_dataset.csv.customer_id -> olist_customers_dataset.csv.customer_id (confidence=1.00, evidence=both)
  olist_products_dataset.csv.product_category_name -> product_category_name_translation.csv.product_category_name (confidence=1.00, evidence=both)
```
