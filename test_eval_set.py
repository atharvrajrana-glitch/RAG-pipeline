apple_eval_dataset = [
    {
        "question": "What is the URL for Apple's external helpline?",
        "golden_context": "Apple's external helpline (apple.ethicspoint.com) also allows employees and external parties to report concerns with the option of remaining anonymous, where permissible under applicable laws. [cite: 105]",
        "ground_truth": "The URL is apple.ethicspoint.com. [cite: 105]",
        "answer": "" # TODO: Let your LLM generate this at runtime
    },
    {
        "question": "Can employees use legal drugs if it impairs their job performance?",
        "golden_context": "You are not permitted to be under the influence of any legal or illegal drug that impairs your ability to perform your job... [cite: 146]",
        "ground_truth": "No, employees are not permitted to be under the influence of any legal or illegal drug that impairs their ability to perform their job. [cite: 146]",
        "answer": ""
    },
    {
        "question": "Can an employee create an informal side deal without Legal oversight?",
        "golden_context": "Side deals, side letters, or other informal documentation created by employees without Legal oversight are impermissible. [cite: 230]",
        "ground_truth": "No, side deals or informal documentation created without Legal oversight are impermissible. [cite: 230]",
        "answer": ""
    },
    {
        "question": "What is the maximum value of a gift an employee under the $150 gift rule can accept?",
        "golden_context": "Employees under the $150 gift rule may only give or accept gifts if the value is $150 or less, unless one of the key exceptions below applies. [cite: 439]",
        "ground_truth": "The maximum value is $150 or less, unless a key exception applies. [cite: 439]",
        "answer": ""
    },
    {
        "question": "Are Apple Store employees allowed to accept free tickets to conferences offered by a vendor?",
        "golden_context": "Conferences. With the exception of Operations and Apple Store employees, free tickets to conferences that are offered by a vendor, supplier or other third party are permissible if the tickets are free to all attendees... [cite: 450]",
        "ground_truth": "No, the exception for free conference tickets does not apply to Operations and Apple Store employees. [cite: 450]",
        "answer": ""
    },
    {
        "question": "Can an Apple employee share or sell an app they created on the App Store?",
        "golden_context": "You cannot join the Developer Program or share, sell, or distribute apps, stickers, or other media (for iOS, Android, or any other operating system), unless required for Apple business purposes. [cite: 354]",
        "ground_truth": "No, employees cannot share, sell, or distribute apps unless required for Apple business purposes. [cite: 354]",
        "answer": ""
    },
    {
        "question": "Are employees allowed to engage in short sales of Apple stock?",
        "golden_context": "Short sales, transactions that hedge or offset, or are designed to hedge or offset any decrease in the value of Apple securities and transactions in derivatives of Apple stock, are prohibited at all times... [cite: 392]",
        "ground_truth": "No, short sales of Apple stock are prohibited at all times. [cite: 392]",
        "answer": ""
    },
    {
        "question": "What is the exception for making a facilitating payment to a government official?",
        "golden_context": "Facilitating payments are a type of bribe generally used to facilitate or expedite the performance of routine, non-discretionary government action. [cite: 516] These payments are not permissible and are strictly prohibited by Apple. [cite: 517] Exceptions may be made in circumstances that involve an imminent threat to health or safety, and such situations must be immediately reported to Business Conduct. [cite: 518]",
        "ground_truth": "Exceptions may be made in circumstances that involve an imminent threat to health or safety, and must be immediately reported to Business Conduct. [cite: 518]",
        "answer": ""
    },
    {
        "question": "Who must an employee partner with when bidding for business with a government customer?",
        "golden_context": "When dealing with government customers, make sure to partner with Legal when bidding for business, and contact Business Conduct with questions relating to compliance requirements. [cite: 502]",
        "ground_truth": "Employees must partner with Legal when bidding for business. [cite: 502]",
        "answer": ""
    },
    {
        "question": "What defines Third Party Confidential Information?",
        "golden_context": "Third Party Confidential Information is any confidential information disclosed to Apple by customers, partners, suppliers, and other third parties during the course of business. [cite: 182]",
        "ground_truth": "It is any confidential information disclosed to Apple by customers, partners, suppliers, and other third parties during the course of business. [cite: 182]",
        "answer": ""
    },
    {
        "question": "From whom must you get pre-approval for outside speaking engagements relating to Apple's products?",
        "golden_context": "All public or outside speaking engagements that relate to Apple's products or services or reasonably anticipated products or services or public or outside speaking engagements where you could be construed as speaking on behalf of the company, must be pre-approved by your manager and Corporate Communications. [cite: 279]",
        "ground_truth": "You must get pre-approval from your manager and Corporate Communications. [cite: 279]",
        "answer": ""
    },
    {
        "question": "Who must approve charitable donations involving Apple assets that are $100,000 USD or more?",
        "golden_context": "Any donation of 100K USD or more also requires the approval of the Chief Executive Officer or Chief Financial Officer. [cite: 405]",
        "ground_truth": "It requires the approval of the Chief Executive Officer or Chief Financial Officer. [cite: 405]",
        "answer": ""
    },
    {
        "question": "Give two examples of potential money laundering signals when dealing with customers.",
        "golden_context": "If you deal directly with customers or vendors, the following examples may signal potential money laundering: [cite: 533] Attempts to make large payments in cash [cite: 534]... Payments made in currencies other than those specified in the contract [cite: 537]",
        "ground_truth": "Two examples are attempts to make large payments in cash, and payments made in currencies other than those specified in the contract. [cite: 533, 534, 537]",
        "answer": ""
    },
    {
        "question": "How often must Operations managers ensure their employees change positions to work with different suppliers?",
        "golden_context": "Operations managers are responsible for ensuring that their employees who make or significantly influence sourcing, contractual, financial or capacity decisions with suppliers change position every three years so as to work with different suppliers. [cite: 376]",
        "ground_truth": "They must change position every three years. [cite: 376]",
        "answer": ""
    },
    {
        "question": "Does Apple need to give an employee prior notice before disclosing information discovered during a search to law enforcement?",
        "golden_context": "Disclose to law enforcement, without prior notice, any information discovered during a search that may indicate unlawful behavior. [cite: 581]",
        "ground_truth": "No, Apple can disclose this information to law enforcement without prior notice. [cite: 581]",
        "answer": ""
    }
]