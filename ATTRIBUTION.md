This project uses third-party data licensed under Creative Commons.

## Brazilian E-Commerce Public Dataset by Olist

* **Title:** Brazilian E-Commerce Public Dataset by Olist
* **Authors:** Olist and André Sionek (2018)
* **Source:** [Kaggle Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) | DOI: `10.34740/KAGGLE/DSV/195341`
* **License:** [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](https://creativecommons.org)

### Modifications
* **Modified:** Yes
* **Summary of Changes:**
  * Partitioned orders deterministically (via `abs(hash(order_id)) % 100`) into three synthetic sales channels: Shopify (50%), Amazon (30%), and Wholesale (20%).
  * Reshaped each channel into distinct file formats, schemas, and nesting structures (nested JSON for Shopify, nested `OrderTotal` struct JSON for Amazon, and flat `ALL_CAPS` CSV with `MM/dd/yyyy` dates for Wholesale).
  * Split all feeds chronologically at `2018-01-01` into two incremental batches (`batch_1` and `batch_2`).
  * Joined `customer_unique_id` from `olist_customers_dataset.csv` to preserve repeat-buyer identity, synthesized deterministic placeholder emails (`<customer_unique_id>@gmail.com`), and aggregated payment totals (`SUM(payment_value)`) from `olist_order_payments_dataset.csv`.
  * Nested line items (`olist_order_items_dataset.csv`) directly inside Shopify order records and exported separate per-channel line-item feeds for Amazon (`JSON`) and Wholesale (`CSV`).
  * No external records were added; all underlying commercial values remain derived from the original Olist tables.

### Redistribution & Usage Notice
* **Non-Commercial:** This dataset and any derivative works may not be used for commercial purposes.
* **ShareAlike:** Any modified versions or adaptations of this dataset distributed as part of this project are licensed under the same [CC BY-NC-SA 4.0](https://creativecommons.org) license.

### Citation
```bibtex
@misc{olist_andr__sionek_2018,
  title={Brazilian E-Commerce Public Dataset by Olist},
  url={https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce},
  DOI={10.34740/KAGGLE/DSV/195341},
  publisher={Kaggle},
  author={Olist and André Sionek},
  year={2018}
}
```
