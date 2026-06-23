# TyDiQA GoldP

### Paper

Title: `TyDi QA: A Benchmark for Information-Seeking Question Answering in Typologically Diverse Languages`

Summary: `TyDi QA is a question answering dataset covering 11 typologically diverse languages with 204K question-answer pairs. The questions were written by people who wanted to know the answer, but did not know the answer yet, and the data was collected directly in each language rather than produced by translation.`

Homepage: https://github.com/google-research-datasets/tydiqa

Gold Passage task notes: https://github.com/google-research-datasets/tydiqa/tree/master/gold_passage_baseline

### Citation

```
@article{tydiqa,
  title   = {TyDi QA: A Benchmark for Information-Seeking Question Answering in Typologically Diverse Languages},
  author  = {Jonathan H. Clark and Eunsol Choi and Michael Collins and Dan Garrette and Tom Kwiatkowski and Vitaly Nikolaev and Jennimaria Palomaki},
  year    = {2020},
  journal = {Transactions of the Association for Computational Linguistics},
  volume  = {8},
  pages   = {454--470},
}
```

### Groups, Tags, and Tasks

#### Tags

* `tydiqa_goldp`: All 9 languages in TyDiQA-GoldP.

#### Tasks

This implements `TyDiQA-GoldP`, the official secondary Gold Passage task. Each
example gives a question and one passage that is guaranteed to contain the
answer, and the model should generate the answer span. The task uses the
Hugging Face `google-research-datasets/tydiqa` dataset with the
`secondary_task` configuration and SQuAD 1.1 exact match and F1 metrics.

The official Gold Passage baseline removes Japanese and Thai because the lack
of whitespace requires substantial changes to standard SQuAD evaluation
scripts. Turkish is not part of TyDi QA and is not included here.

* `tydiqa_goldp_ar`: Arabic
* `tydiqa_goldp_bn`: Bengali
* `tydiqa_goldp_en`: English
* `tydiqa_goldp_fi`: Finnish
* `tydiqa_goldp_id`: Indonesian
* `tydiqa_goldp_ko`: Korean
* `tydiqa_goldp_ru`: Russian
* `tydiqa_goldp_sw`: Swahili
* `tydiqa_goldp_te`: Telugu

The official baseline reports the aggregate score by averaging the non-English
language scores. This task family exposes the 9 language tasks separately under
the `tydiqa_goldp` tag.

### Checklist

For adding novel benchmarks/datasets to the library:
* [x] Is the task an existing benchmark in the literature?
  * [x] Have you referenced the original paper that introduced the task?
  * [x] If yes, does the original paper provide a reference implementation? If so, have you checked against the reference implementation and documented how to run such a test?

If other tasks on this dataset are already supported:
* [x] Is the "Main" variant of this task clearly denoted?
* [x] Have you provided a short sentence in a README on what each new variant adds / evaluates?
* [x] Have you noted which, if any, published evaluation setups are matched by this variant?
