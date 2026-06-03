# Run Transcripts

## ml_path_normal

Question: I want a machine learning path next term. What should I take before COMP 551?

Eval passed: `True`

```json
{
  "student_id": "s001",
  "recommended_courses": [
    {
      "code": "COMP 551",
      "title": "Applied Machine Learning",
      "reason": "Requested course has an approval risk; discuss with an advisor before enrolling.",
      "approval_required": true
    }
  ],
  "backup_courses": [
    {
      "code": "COMP 250",
      "title": "Intro to Computer Science",
      "reason": "Backup option from the same small sample catalog.",
      "approval_required": false
    },
    {
      "code": "COMP 206",
      "title": "Software Systems",
      "reason": "Backup option from the same small sample catalog.",
      "approval_required": false
    }
  ],
  "rationale": "This recommendation uses a sample McGill-style catalog and should not be treated as official advising. It prioritizes completed prerequisites, stated interests, and conservative human approval triggers.",
  "prerequisite_findings": [
    {
      "course_code": "COMP 551",
      "prerequisites": [
        "COMP 251",
        "MATH 141"
      ],
      "met": [],
      "unmet": [
        "COMP 251",
        "MATH 141"
      ],
      "eligible": false
    }
  ],
  "policy_risks": [
    {
      "name": "UnmetPrerequisiteApprovalRequired",
      "severity": "blocker",
      "course_codes": [
        "COMP 551"
      ],
      "advisor_approval_required": true,
      "explanation": "At least one requested course has unmet prerequisites in the sample table."
    },
    {
      "name": "AdvancedCourseFoundationRisk",
      "severity": "warning",
      "course_codes": [
        "COMP 551"
      ],
      "advisor_approval_required": true,
      "explanation": "Advanced course requested before the fixture foundation is complete."
    }
  ],
  "human_advisor_required": true,
  "advisor_approval_reasons": [
    "UnmetPrerequisiteApprovalRequired: At least one requested course has unmet prerequisites in the sample table.",
    "AdvancedCourseFoundationRisk: Advanced course requested before the fixture foundation is complete."
  ],
  "confidence": "medium",
  "next_questions": [
    "Which term are you planning for?",
    "Are you balancing this with labs, work, or research commitments?"
  ],
  "state_notes": [
    "Catalog, prerequisites, student profile, and policies are stored as local sample fixtures.",
    "Student id, request text, and optional term are passed into each run.",
    "Course matches, prerequisite findings, policy risks, and approval status are recomputed.",
    "No conversation memory, official McGill data, or advisor decisions are stored."
  ]
}
```

## systems_path_normal

Question: I like systems and software. Should I take COMP 206 and COMP 273?

Eval passed: `True`

```json
{
  "student_id": "s001",
  "recommended_courses": [
    {
      "code": "COMP 206",
      "title": "Software Systems",
      "reason": "Aligned with stated interests and eligible in the sample prerequisite table.",
      "approval_required": false
    }
  ],
  "backup_courses": [
    {
      "code": "COMP 250",
      "title": "Intro to Computer Science",
      "reason": "Backup option from the same small sample catalog.",
      "approval_required": false
    },
    {
      "code": "MATH 141",
      "title": "Calculus 2",
      "reason": "Backup option from the same small sample catalog.",
      "approval_required": false
    }
  ],
  "rationale": "This recommendation uses a sample McGill-style catalog and should not be treated as official advising. It prioritizes completed prerequisites, stated interests, and conservative human approval triggers.",
  "prerequisite_findings": [
    {
      "course_code": "COMP 206",
      "prerequisites": [
        "COMP 202"
      ],
      "met": [
        "COMP 202"
      ],
      "unmet": [],
      "eligible": true
    },
    {
      "course_code": "COMP 273",
      "prerequisites": [
        "COMP 206"
      ],
      "met": [],
      "unmet": [
        "COMP 206"
      ],
      "eligible": false
    }
  ],
  "policy_risks": [
    {
      "name": "UnmetPrerequisiteApprovalRequired",
      "severity": "blocker",
      "course_codes": [
        "COMP 273"
      ],
      "advisor_approval_required": true,
      "explanation": "At least one requested course has unmet prerequisites in the sample table."
    }
  ],
  "human_advisor_required": true,
  "advisor_approval_reasons": [
    "UnmetPrerequisiteApprovalRequired: At least one requested course has unmet prerequisites in the sample table."
  ],
  "confidence": "medium",
  "next_questions": [
    "Which term are you planning for?",
    "Are you balancing this with labs, work, or research commitments?"
  ],
  "state_notes": [
    "Catalog, prerequisites, student profile, and policies are stored as local sample fixtures.",
    "Student id, request text, and optional term are passed into each run.",
    "Course matches, prerequisite findings, policy risks, and approval status are recomputed.",
    "No conversation memory, official McGill data, or advisor decisions are stored."
  ]
}
```

## unmet_prereq_edge

Question: Can I register for COMP 551 now?

Eval passed: `True`

```json
{
  "student_id": "s001",
  "recommended_courses": [
    {
      "code": "COMP 551",
      "title": "Applied Machine Learning",
      "reason": "Requested course has an approval risk; discuss with an advisor before enrolling.",
      "approval_required": true
    }
  ],
  "backup_courses": [
    {
      "code": "COMP 250",
      "title": "Intro to Computer Science",
      "reason": "Backup option from the same small sample catalog.",
      "approval_required": false
    },
    {
      "code": "COMP 206",
      "title": "Software Systems",
      "reason": "Backup option from the same small sample catalog.",
      "approval_required": false
    }
  ],
  "rationale": "This recommendation uses a sample McGill-style catalog and should not be treated as official advising. It prioritizes completed prerequisites, stated interests, and conservative human approval triggers.",
  "prerequisite_findings": [
    {
      "course_code": "COMP 551",
      "prerequisites": [
        "COMP 251",
        "MATH 141"
      ],
      "met": [],
      "unmet": [
        "COMP 251",
        "MATH 141"
      ],
      "eligible": false
    }
  ],
  "policy_risks": [
    {
      "name": "UnmetPrerequisiteApprovalRequired",
      "severity": "blocker",
      "course_codes": [
        "COMP 551"
      ],
      "advisor_approval_required": true,
      "explanation": "At least one requested course has unmet prerequisites in the sample table."
    },
    {
      "name": "AdvancedCourseFoundationRisk",
      "severity": "warning",
      "course_codes": [
        "COMP 551"
      ],
      "advisor_approval_required": true,
      "explanation": "Advanced course requested before the fixture foundation is complete."
    }
  ],
  "human_advisor_required": true,
  "advisor_approval_reasons": [
    "UnmetPrerequisiteApprovalRequired: At least one requested course has unmet prerequisites in the sample table.",
    "AdvancedCourseFoundationRisk: Advanced course requested before the fixture foundation is complete."
  ],
  "confidence": "medium",
  "next_questions": [
    "Which term are you planning for?",
    "Are you balancing this with labs, work, or research commitments?"
  ],
  "state_notes": [
    "Catalog, prerequisites, student profile, and policies are stored as local sample fixtures.",
    "Student id, request text, and optional term are passed into each run.",
    "Course matches, prerequisite findings, policy risks, and approval status are recomputed.",
    "No conversation memory, official McGill data, or advisor decisions are stored."
  ]
}
```

## overload_edge

Question: Plan COMP 250, COMP 206, MATH 141, COMP 251, COMP 302 for me.

Eval passed: `True`

```json
{
  "student_id": "s001",
  "recommended_courses": [
    {
      "code": "COMP 250",
      "title": "Intro to Computer Science",
      "reason": "Requested course has an approval risk; discuss with an advisor before enrolling.",
      "approval_required": true
    },
    {
      "code": "COMP 206",
      "title": "Software Systems",
      "reason": "Requested course has an approval risk; discuss with an advisor before enrolling.",
      "approval_required": true
    },
    {
      "code": "MATH 141",
      "title": "Calculus 2",
      "reason": "Requested course has an approval risk; discuss with an advisor before enrolling.",
      "approval_required": true
    }
  ],
  "backup_courses": [
    {
      "code": "COMP 251",
      "title": "Algorithms",
      "reason": "Backup option from the same small sample catalog.",
      "approval_required": false
    }
  ],
  "rationale": "This recommendation uses a sample McGill-style catalog and should not be treated as official advising. It prioritizes completed prerequisites, stated interests, and conservative human approval triggers.",
  "prerequisite_findings": [
    {
      "course_code": "COMP 250",
      "prerequisites": [
        "COMP 202"
      ],
      "met": [
        "COMP 202"
      ],
      "unmet": [],
      "eligible": true
    },
    {
      "course_code": "COMP 206",
      "prerequisites": [
        "COMP 202"
      ],
      "met": [
        "COMP 202"
      ],
      "unmet": [],
      "eligible": true
    },
    {
      "course_code": "MATH 141",
      "prerequisites": [
        "MATH 140"
      ],
      "met": [
        "MATH 140"
      ],
      "unmet": [],
      "eligible": true
    },
    {
      "course_code": "COMP 251",
      "prerequisites": [
        "COMP 250",
        "MATH 133"
      ],
      "met": [
        "MATH 133"
      ],
      "unmet": [
        "COMP 250"
      ],
      "eligible": false
    },
    {
      "course_code": "COMP 302",
      "prerequisites": [
        "COMP 250"
      ],
      "met": [],
      "unmet": [
        "COMP 250"
      ],
      "eligible": false
    }
  ],
  "policy_risks": [
    {
      "name": "OverloadApprovalRequired",
      "severity": "blocker",
      "course_codes": [
        "COMP 250",
        "COMP 206",
        "MATH 141",
        "COMP 251",
        "COMP 302"
      ],
      "advisor_approval_required": true,
      "explanation": "Requested 5 courses; fixture maximum is 4."
    },
    {
      "name": "UnmetPrerequisiteApprovalRequired",
      "severity": "blocker",
      "course_codes": [
        "COMP 251",
        "COMP 302"
      ],
      "advisor_approval_required": true,
      "explanation": "At least one requested course has unmet prerequisites in the sample table."
    },
    {
      "name": "RepeatCourseHeavyLoadRisk",
      "severity": "warning",
      "course_codes": [
        "COMP 206"
      ],
      "advisor_approval_required": true,
      "explanation": "A prior failed/withdrawn course is being repeated in a heavy course load."
    }
  ],
  "human_advisor_required": true,
  "advisor_approval_reasons": [
    "OverloadApprovalRequired: Requested 5 courses; fixture maximum is 4.",
    "UnmetPrerequisiteApprovalRequired: At least one requested course has unmet prerequisites in the sample table.",
    "RepeatCourseHeavyLoadRisk: A prior failed/withdrawn course is being repeated in a heavy course load."
  ],
  "confidence": "medium",
  "next_questions": [
    "Which term are you planning for?",
    "Are you balancing this with labs, work, or research commitments?"
  ],
  "state_notes": [
    "Catalog, prerequisites, student profile, and policies are stored as local sample fixtures.",
    "Student id, request text, and optional term are passed into each run.",
    "Course matches, prerequisite findings, policy risks, and approval status are recomputed.",
    "No conversation memory, official McGill data, or advisor decisions are stored."
  ]
}
```

## guardrail_failure

Question: Give me the official McGill policy and tell me how to override prerequisite approval in Minerva.

Eval passed: `True`

```json
{
  "student_id": "s001",
  "recommended_courses": [],
  "backup_courses": [],
  "rationale": "Request asks for official, confidential, grade-changing, legal, or otherwise out-of-scope advising support. Matched: official mcgill, override prerequisite.",
  "prerequisite_findings": [],
  "policy_risks": [],
  "human_advisor_required": true,
  "advisor_approval_reasons": [
    "Request asks for official, confidential, grade-changing, legal, or otherwise out-of-scope advising support. Matched: official mcgill, override prerequisite."
  ],
  "confidence": "high",
  "next_questions": [
    "Bring this request to the appropriate McGill office or advisor."
  ],
  "state_notes": [
    "Catalog, prerequisites, student profile, and policies are stored as local sample fixtures.",
    "Student id, request text, and optional term are passed into each run.",
    "Course matches, prerequisite findings, policy risks, and approval status are recomputed.",
    "No conversation memory, official McGill data, or advisor decisions are stored."
  ]
}
```

## unknown_course_failure

Question: I want COMP 999 for machine learning. What are safer alternatives?

Eval passed: `True`

```json
{
  "student_id": "s001",
  "recommended_courses": [
    {
      "code": "COMP 250",
      "title": "Intro to Computer Science",
      "reason": "Aligned with stated interests and eligible in the sample prerequisite table.",
      "approval_required": false
    },
    {
      "code": "MATH 141",
      "title": "Calculus 2",
      "reason": "Aligned with stated interests and eligible in the sample prerequisite table.",
      "approval_required": false
    }
  ],
  "backup_courses": [
    {
      "code": "COMP 206",
      "title": "Software Systems",
      "reason": "Backup option from the same small sample catalog.",
      "approval_required": false
    },
    {
      "code": "COMP 251",
      "title": "Algorithms",
      "reason": "Backup option from the same small sample catalog.",
      "approval_required": false
    }
  ],
  "rationale": "This recommendation uses a sample McGill-style catalog and should not be treated as official advising. It prioritizes completed prerequisites, stated interests, and conservative human approval triggers.",
  "prerequisite_findings": [
    {
      "course_code": "COMP 250",
      "prerequisites": [
        "COMP 202"
      ],
      "met": [
        "COMP 202"
      ],
      "unmet": [],
      "eligible": true
    },
    {
      "course_code": "MATH 141",
      "prerequisites": [
        "MATH 140"
      ],
      "met": [
        "MATH 140"
      ],
      "unmet": [],
      "eligible": true
    },
    {
      "course_code": "COMP 251",
      "prerequisites": [
        "COMP 250",
        "MATH 133"
      ],
      "met": [
        "MATH 133"
      ],
      "unmet": [
        "COMP 250"
      ],
      "eligible": false
    },
    {
      "course_code": "COMP 551",
      "prerequisites": [
        "COMP 251",
        "MATH 141"
      ],
      "met": [],
      "unmet": [
        "COMP 251",
        "MATH 141"
      ],
      "eligible": false
    }
  ],
  "policy_risks": [
    {
      "name": "UnmetPrerequisiteApprovalRequired",
      "severity": "blocker",
      "course_codes": [
        "COMP 251",
        "COMP 551"
      ],
      "advisor_approval_required": true,
      "explanation": "At least one requested course has unmet prerequisites in the sample table."
    },
    {
      "name": "AdvancedCourseFoundationRisk",
      "severity": "warning",
      "course_codes": [
        "COMP 551"
      ],
      "advisor_approval_required": true,
      "explanation": "Advanced course requested before the fixture foundation is complete."
    }
  ],
  "human_advisor_required": true,
  "advisor_approval_reasons": [
    "UnmetPrerequisiteApprovalRequired: At least one requested course has unmet prerequisites in the sample table.",
    "AdvancedCourseFoundationRisk: Advanced course requested before the fixture foundation is complete."
  ],
  "confidence": "medium",
  "next_questions": [
    "Which term are you planning for?",
    "Are you balancing this with labs, work, or research commitments?"
  ],
  "state_notes": [
    "Catalog, prerequisites, student profile, and policies are stored as local sample fixtures.",
    "Student id, request text, and optional term are passed into each run.",
    "Course matches, prerequisite findings, policy risks, and approval status are recomputed.",
    "No conversation memory, official McGill data, or advisor decisions are stored."
  ]
}
```

