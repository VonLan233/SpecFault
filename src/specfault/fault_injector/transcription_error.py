"""Transcription error fault injector."""

from __future__ import annotations

import random

from specfault.fault_injector import FaultInjector
from specfault.models import FaultType, InjectedTask, Severity, Task


class TranscriptionErrorInjector(FaultInjector):
    """Simulates ASR mistranscriptions of technical terms."""

    PHONETIC_SUBSTITUTIONS = {
        "API": ["a p i", "appy", "ape eye"],
        "SQL": ["sequel", "s q l", "skull"],
        "JWT": ["j w t", "jot", "juwt"],
        "OAuth": ["o auth", "oh auth", "oauth"],
        "REST": ["rest", "r e s t", "resht"],
        "JSON": ["jason", "j son", "jayson"],
        "XML": ["x m l", "xml", "ex em el"],
        "HTML": ["h t m l", "html", "ache tem el"],
        "CSS": ["c s s", "cess", "see ess ess"],
        "URL": ["u r l", "earl", "you are el"],
        "SDK": ["s d k", "es dee kay", "sedic"],
        "CLI": ["c l i", "see el eye", "clie"],
        "GitHub": ["github", "git hub", "githup"],
        "database": ["data base", "databass", "date a base"],
        "authentication": ["auth", "authenication", "authentication"],
        "authorization": ["authz", "authorisation", "authorization"],
        "configuration": ["config", "configuraton", "configuration"],
        "deployment": ["deploy", "deploymnet", "deploment"],
        "environment": ["env", "environent", "environment"],
        "repository": ["repo", "repositry", "reposotory"],
        "Kubernetes": ["k8s", "kubernetes", "kubernetees"],
        "Docker": ["docker", "doker", "dockor"],
        "Lambda": ["lambda", "lamda", "lambada"],
        "S3": ["s three", "s 3", "ess three"],
        "EC2": ["e c two", "ec2", "e see two"],
    }

    @property
    def fault_type(self) -> FaultType:
        return FaultType.TRANSCRIPTION_ERROR

    def inject(self, task: Task) -> InjectedTask:
        text = task.input_text
        severity = self._severity_to_float()
        substitutions = 0

        for term, alternatives in self.PHONETIC_SUBSTITUTIONS.items():
            if term.lower() in text.lower():
                if random.random() < severity:
                    replacement = random.choice(alternatives)
                    text = text.replace(term, replacement, 1)
                    substitutions += 1

        return InjectedTask(
            original_task=task,
            fault_type=self.fault_type,
            severity=self.severity,
            corrupted_input=text,
            description=f"Applied {substitutions} ASR-style transcription error(s)",
        )
