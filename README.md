Last updated: 2026-12-06

# مكتبة automaton للغة APL

مكتبة automaton للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `automaton`.

## التثبيت

```
عمار مكتبة تحميل automaton
```

أو من داخل مشروعك:

```apl
استورد automaton
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `automaton`، فلازم تكون متسطبة:

```
pip install automaton
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 34، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوتوماتون_رونيرس_رونير` | `automaton.runners.Runner` | دالة |
| `اوتوماتون_رونيرس_رونير_شغّل` | `automaton.runners.Runner.run` | دالة |
| `اوتوماتون_رونيرس_رونير_شغّل_تكرار` | `automaton.runners.Runner.run_iter` | دالة |
| `اوتوماتون_رونيرس_فينيت_رونير` | `automaton.runners.FiniteRunner` | دالة |
| `اوتوماتون_رونيرس_فينيت_رونير_شغّل` | `automaton.runners.FiniteRunner.run` | دالة |
| `اوتوماتون_رونيرس_فينيت_رونير_شغّل_تكرار` | `automaton.runners.FiniteRunner.run_iter` | دالة |
| `اوتوماتون_رونيرس_هيرارتشيكال_رونير` | `automaton.runners.HierarchicalRunner` | دالة |
| `اوتوماتون_رونيرس_هيرارتشيكال_رونير_شغّل` | `automaton.runners.HierarchicalRunner.run` | دالة |
| `اوتوماتون_رونيرس_هيرارتشيكال_رونير_شغّل_تكرار` | `automaton.runners.HierarchicalRunner.run_iter` | دالة |
| `اوتوماتون_كونفيرتيرس_بيدوت_كونفيرت` | `automaton.converters.pydot.convert` | دالة |
| `اوتوماتون_ماتشينيس_حالة` | `automaton.machines.State` | دالة |
| `اوتوماتون_ماتشينيس_حالة_قاموس` | `automaton.machines.StateDict` | دالة |
| `اوتوماتون_ماتشينيس_ريكتيون_بروتوكول` | `automaton.machines.ReactionProtocol` | دالة |
| `اوتوماتون_ماتشينيس_فينيت_ماتشين` | `automaton.machines.FiniteMachine` | دالة |
| `اوتوماتون_ماتشينيس_فينيت_ماتشين_أضف_ترانسيتيون` | `automaton.machines.FiniteMachine.add_transition` | دالة |
| `اوتوماتون_ماتشينيس_فينيت_ماتشين_أضف_حالة` | `automaton.machines.FiniteMachine.add_state` | دالة |
| `اوتوماتون_ماتشينيس_فينيت_ماتشين_أضف_ريكتيون` | `automaton.machines.FiniteMachine.add_reaction` | دالة |
| `اوتوماتون_ماتشينيس_فينيت_ماتشين_انسخ` | `automaton.machines.FiniteMachine.copy` | دالة |
| `اوتوماتون_ماتشينيس_فينيت_ماتشين_بروسيس_يفينت` | `automaton.machines.FiniteMachine.process_event` | دالة |
| `اوتوماتون_ماتشينيس_فينيت_ماتشين_بفورمات` | `automaton.machines.FiniteMachine.pformat` | دالة |
| `اوتوماتون_ماتشينيس_فينيت_ماتشين_بويلد` | `automaton.machines.FiniteMachine.build` | دالة |
| `اوتوماتون_ماتشينيس_فينيت_ماتشين_فريز` | `automaton.machines.FiniteMachine.freeze` | دالة |
| `اوتوماتون_ماتشينيس_فينيت_ماتشين_هل_اكتيونابل_يفينت` | `automaton.machines.FiniteMachine.is_actionable_event` | دالة |
| `اوتوماتون_ماتشينيس_فينيت_ماتشين_ينيتياليز` | `automaton.machines.FiniteMachine.initialize` | دالة |
| `اوتوماتون_ماتشينيس_هيرارتشيكال_فينيت_ماتشين` | `automaton.machines.HierarchicalFiniteMachine` | دالة |
| `اوتوماتون_ماتشينيس_هيرارتشيكال_فينيت_ماتشين_أضف_حالة` | `automaton.machines.HierarchicalFiniteMachine.add_state` | دالة |
| `اوتوماتون_ماتشينيس_هيرارتشيكال_فينيت_ماتشين_انسخ` | `automaton.machines.HierarchicalFiniteMachine.copy` | دالة |
| `اوتوماتون_ماتشينيس_هيرارتشيكال_فينيت_ماتشين_ينيتياليز` | `automaton.machines.HierarchicalFiniteMachine.initialize` | دالة |
| `اوتوماتون_يكسيبتيونس_اوتوماتون_استثناء` | `automaton.exceptions.AutomatonException` | دالة |
| `اوتوماتون_يكسيبتيونس_دوبليكات` | `automaton.exceptions.Duplicate` | دالة |
| `اوتوماتون_يكسيبتيونس_فروزين_ماتشين` | `automaton.exceptions.FrozenMachine` | دالة |
| `اوتوماتون_يكسيبتيونس_نوت_فاوند` | `automaton.exceptions.NotFound` | دالة |
| `اوتوماتون_يكسيبتيونس_نوت_ينيتياليزيد` | `automaton.exceptions.NotInitialized` | دالة |
| `اوتوماتون_يكسيبتيونس_ينفاليد_حالة` | `automaton.exceptions.InvalidState` | دالة |
| `اوتوماتون_كونفيرتيرس_بيدوت_PYDOT_افيلابل` | `automaton.converters.pydot.PYDOT_AVAILABLE` | ثابت |
