import streamlit as st
import pandas as pd
import random

# --- COMPLETE UCC & CONTRACTS OUTLINE DICTIONARY BASE (UPDATED W/ CASES & MEMORY AIDS) ---
default_rules = [
    {
        "Rule Name": "Valid Contract",
        "Definition": "formed when there is a valid offer, an unconditional acceptance, and an exchange of bargained-for consideration. It must have no defenses to formation.",
        "Memory Aid": "Acronym O-A-C (Offer, Acceptance, Consideration) with no defenses.",
        "Cases": "Case 1: Lucy v. Zehmer - A valid contract is formed based on the objective, outward manifestation of assent, even if one party subjectively claims they were joking.\n\nCase 2: Hamer v. Sidway - Forbearance of a legal right (like choosing not to drink or smoke) serves as valid consideration to form a binding contract."
    },
    {
        "Rule Name": "Predominant Purpose Clause (Bifurcation)",
        "Definition": "Deciding whether UCC or common law governs is based on 1) contract language, 2) nature of the business, 3) contract reason, and 3) value comparison. Modernly, courts tend to use the bifurcation approach under the 2022 UCC Amendments. Article 2 applies to the goods portion of the contract and the rest CL.",
        "Memory Aid": "The Scale Test: Weigh the cost of the goods vs. the cost of the services; whichever is heavier dictates whether UCC or Common Law governs.",
        "Cases": "Case 1: Bonebrake v. Cox - Established the \"predominant purpose\" test to determine whether the UCC or common law applies to a mixed contract.\n\nCase 2: Princess Cruises, Inc. v. General Electric Co. - Demonstrated that when services (repairing a ship) predominate over the incidental goods supplied, common law governs."
    },
    {
        "Rule Name": "Goods",
        "Definition": "Movable at the time it’s identified in a contract. (not raffle, lotto, stocks, insurance)",
        "Memory Aid": "The Forklift Rule: If a forklift can physically move it at the exact time of contracting, it is a good.",
        "Cases": "Case 1: Advent Systems Ltd. v. Unisys Corp. - Software provided on a physical medium constitutes a \"movable good\" governed by the UCC.\n\nCase 2: Epstein v. Giannattasio - Beauty salon treatments are predominantly services, not movable goods, so the UCC does not apply."
    },
    {
        "Rule Name": "Merchant",
        "Definition": "Deals in goods of a kind, holds themselves out to have particular knowledge and skill, or employs a broker with the specific knowledge and skill.",
        "Memory Aid": "Acronym DESK (Deals in goods, Employs a broker, or holds Special Knowledge).",
        "Cases": "Case 1: Decatur Cooperative Association v. Urban - A farmer with extensive experience selling crops can be classified as a merchant under the UCC due to specialized knowledge.\n\nCase 2: Zimmerman v. U.S. - Clarified that merely holding occasional sales does not make one a merchant; it requires dealing in goods of that specific kind."
    },
    {
        "Rule Name": "Firm Offer",
        "Definition": "An offer in a signed writing that gives assurance it will be held open. It is not revocable for lack of consideration. If no time is stated, it remains open for a reasonable time, not to exceed 3 months.",
        "Memory Aid": "Acronym M-W-S-3 (Merchant, Written, Signed, 3 months maximum).",
        "Cases": "Case 1: Mid-South Packers, Inc. v. Shoney's, Inc. - A firm offer stays open without consideration but automatically expires after three months if not accepted.\n\nCase 2: City University of New York v. Finalco, Inc. - A written, signed assurance by a merchant to keep an offer open cannot be revoked prior to its stated expiration."
    },
    {
        "Rule Name": "Accept or Return",
        "Definition": "A consumer legally accepts a vendor's offer and becomes bound by all terms enclosed within a product's packaging by retaining the goods beyond the specified return period.",
        "Memory Aid": "Silence = Assent once the specified return window closes.",
        "Cases": "Case 1: ProCD, Inc. v. Zeidenberg - A buyer is bound by \"shrinkwrap\" software terms if they fail to return the product after having a chance to read them.\n\nCase 2: Hill v. Gateway 2000, Inc. - Keeping a computer beyond the 30-day return window constitutes acceptance of the arbitration clause enclosed in the packaging."
    },
    {
        "Rule Name": "Open Price Term",
        "Definition": "Parties can conclude a contract even if the price is not settled. In such cases, the UCC gap filler dictates the price is a \"reasonable price at the time of delivery.\"",
        "Memory Aid": "The Gap Filler: No price, no problem; the UCC fills the gap with the reasonable market rate at the time of delivery.",
        "Cases": "Case 1: Oglebay Norton Co. v. Armco, Inc. - The court may enforce a contract and impose a reasonable price if the parties intended to be bound but failed to agree on a specific figure.\n\nCase 2: Schmieder v. Standard Oil Co. of Indiana - When an exact price isn't settled, the UCC gap-filler supplies a reasonable market price at the time of delivery."
    },
    {
        "Rule Name": "Requirements Contract",
        "Definition": "where quantity is measured by the buyer's \"requirements\" is valid. It means such actual requirements as may occur in good faith, provided no quantity unreasonably disproportionate to a stated estimate or normal prior requirements may be demanded.",
        "Memory Aid": "Acronym GF-ND (Good Faith, No Disproportionate demands).",
        "Cases": "Case 1: Eastern Air Lines, Inc. v. Gulf Oil Corp. - Good faith governs requirements contracts, preventing buyers from demanding highly disproportionate quantities due to market shifts.\n\nCase 2: Empire Gas Corp. v. American Bakeries Co. - A buyer cannot simply reduce their requirements to zero without a legitimate, good faith business reason."
    },
    {
        "Rule Name": "Statute of Frauds",
        "Definition": "An agreement for the sale of goods for $500 or more is unenforceable without a sufficient written record.",
        "Memory Aid": "The $500 Threshold: If the goods hit half a grand, the ink must hit the paper.",
        "Cases": "Case 1: C.R. Klewin, Inc. v. Flagship Properties, Inc. - Highlights the overarching principle that certain high-value or long-term contracts require a writing to prevent fraudulent claims.\n\nCase 2: Crabtree v. Elizabeth Arden Sales Corp. - Multiple related documents can be pieced together to satisfy the written record requirement of the Statute of Frauds."
    },
    {
        "Rule Name": "Infancy",
        "Definition": "A minor lacks the capacity under state law to bind themselves to a simple contract.",
        "Memory Aid": "Under 18, Under-bound: Minors hold the absolute legal key to void a contract.",
        "Cases": "Case 1: Dodson v. Shrader - While a minor can void a contract, they may have to compensate the seller for the depreciation of the returned good.\n\nCase 2: Kiefer v. Fred Howe Motors, Inc. - An emancipated minor still retains the absolute legal right to void a contract for the purchase of a vehicle."
    },
    {
        "Rule Name": "Duress",
        "Definition": "Circumstances surrounding the transaction that make the original obligation completely void.",
        "Memory Aid": "The Gun to the Head Standard: Original obligations are voided when extreme circumstances or threats compel agreement.",
        "Cases": "Case 1: Austin Instrument, Inc. v. Loral Corp. - Economic duress voids a contract if a party is forced to agree to new terms simply to prevent financial ruin.\n\nCase 2: Totem Marine Tug & Barge, Inc. v. Alyeska Pipeline Service Co. - Withholding a desperately needed payment to force a harsh settlement constitutes invalidating economic duress."
    },
    {
        "Rule Name": "Lack of Legal Capacity",
        "Definition": "An inability to form a binding contract, treated as a real defense.",
        "Memory Aid": "The Mental Fog Defense: If a cognitive inability prevents forming a binding intent, the defense is real.",
        "Cases": "Case 1: Ortelere v. Teachers' Retirement Board - A contract is voidable if one party lacks the cognitive capacity to understand the transaction due to mental illness.\n\nCase 2: Farnum v. Silvano - A contract executed during a period where dementia impaired the party's understanding of the transaction's consequences is voidable."
    },
    {
        "Rule Name": "Illegality",
        "Definition": "A transaction occurring under circumstances that render the obligation entirely null and void.",
        "Memory Aid": "No Courts for Cartels: The law will not enforce a transaction built on illicit circumstances.",
        "Cases": "Case 1: Bovard v. American Horse Enterprises, Inc. - A contract for the sale of a business manufacturing drug paraphernalia is void against public policy.\n\nCase 2: Sinnar v. Le Roy - Agreements designed to secure a liquor license through bribery are inherently illegal and entirely unenforceable."
    },
    {
        "Rule Name": "Fraud",
        "Definition": "Specifically, fraud in the factum (procuring a signature without the party's knowledge of the document's true nature) or fraud in the inducement.",
        "Memory Aid": "Factum vs. Inducement: Factum is lying about what they are signing; Inducement is lying about why they should sign.",
        "Cases": "Case 1: Vokes v. Arthur Murray, Inc. - Fraud in the inducement occurs when a party uses deceptive, false flattery to secure an agreement.\n\nCase 2: Hill v. Jones - The intentional failure to disclose known, hidden defects (like termite damage) constitutes actionable fraud."
    },
    {
        "Rule Name": "Unconscionability",
        "Definition": "The court may refuse to enforce a contract or term if the agreement as a whole is found to be unconscionable, typically involving an absence of meaningful choice and unreasonably favorable terms.",
        "Memory Aid": "The Shock the Conscience Standard: An absence of meaningful choice combined with mathematically absurd terms.",
        "Cases": "Case 1: Williams v. Walker-Thomas Furniture Co. - A complex cross-collateralization clause targeting low-income buyers was deemed unconscionable and unenforceable.\n\nCase 2: Jones v. Star Credit Corp. - An excessive, mathematically disproportionate price markup on a freezer sold to a vulnerable buyer was ruled unconscionable."
    },
    {
        "Rule Name": "Discharge in Insolvency Proceedings",
        "Definition": "A discharge of liability under federal bankruptcy laws bars enforcement of the obligation under state law.",
        "Memory Aid": "The Bankruptcy Trump Card: Federal Chapter 7/11 laws strictly override and bar state contract enforcement.",
        "Cases": "Case 1: Local Loan Co. v. Hunt - A federal bankruptcy discharge successfully completely extinguishes prior obligations and debt assignments.\n\nCase 2: Perez v. Campbell - State laws cannot enforce obligations that have been explicitly discharged under federal bankruptcy protections."
    },
    {
        "Rule Name": "Statute of Frauds (SOF)",
        "Definition": "A contract for the sale of goods for $500 or more is not enforceable unless there is a sufficient record.",
        "Memory Aid": "Acronym MYLEGS (specifically the \"G\" for Goods over $500 requires a sufficient record).",
        "Cases": "Case 1: St. Ansgar Mills, Inc. v. Streit - Emphasizes that large grain purchases require a sufficient written record unless a specific exception applies.\n\nCase 2: Rosenfeld v. Basquiat - A hastily scribbled note in crayon on paper can legally satisfy the SOF if it contains the signature and quantity."
    },
    {
        "Rule Name": "Record",
        "Definition": "Information inscribed on a tangible medium or stored in an electronic or other medium and retrievable in perceivable form. It must indicate a contract was made, contain a quantity term, and be signed by the party against whom enforcement is sought.",
        "Memory Aid": "Acronym TANG (Tangible/digital medium, Accessible, Names a quantity, Genuinely signed).",
        "Cases": "Case 1: Cloud Corp. v. Hasbro, Inc. - Electronic communications like emails that include the sender's name qualify as a signed record.\n\nCase 2: Shattuck v. Klotzbach - Typed names at the end of an email chain legally satisfy the writing and signature requirements of a record."
    },
    {
        "Rule Name": "SOF Exceptions",
        "Definition": "1) Specially manufactured goods (only for goods actually produced), 2) judicial admission, 3) part performance, or 4) the Merchant's exception.",
        "Memory Aid": "Acronym SPAM (Specially manufactured, Part performance, Admission in court, Merchant's exception).",
        "Cases": "Case 1: Colorado Carpet Installation, Inc. v. Palermo - Standard carpets do not fall under the \"specially manufactured\" exception because they could easily be resold.\n\nCase 2: DF Activities Corp. v. Brown - If a party admits in a legal proceeding that a contract was made, the judicial admission exception bypasses the SOF."
    },
    {
        "Rule Name": "Merchant's Exception",
        "Definition": "Applies if both parties are merchants, a confirmatory writing is sent within a reasonable time, the recipient knows its contents, and the recipient fails to object in writing within 10 days.",
        "Memory Aid": "The 10-Day Veto: Between merchants, silence for 10 days after receiving a written confirmation locks in the deal.",
        "Cases": "Case 1: Bazak International Corp. v. Mast Industries, Inc. - Unsigned purchase orders sent between merchants satisfy the SOF if the receiving merchant does not object.\n\nCase 2: GPL Treatment, Ltd. v. Louisiana-Pacific Corp. - A merchant who fails to reply to a written confirmation within 10 days loses their SOF defense."
    },
    {
        "Rule Name": "Parol Evidence Rule (PER)",
        "Definition": "Terms in a writing intended as a final expression of the agreement cannot be contradicted by evidence of prior, modifications after, or contemporaneous oral agreements. An invoice can serve as a final expression. (subsequent oral modifications are valid for common law)",
        "Memory Aid": "The Four Corners Rule: If the final document is fully integrated, anything said outside its four corners is blocked.",
        "Cases": "Case 1: Mitchill v. Lath - A separate oral agreement to remove an icehouse could not be enforced because it contradicted the final written real estate contract.\n\nCase 2: Masterson v. Sine - If a document is only partially integrated, consistent oral terms may be admitted into evidence."
    },
    {
        "Rule Name": "Merger Clause",
        "Definition": "A clause stating the agreement is complete and exclusive, which prevents the introduction of consistent additional terms by confirming the document is a fully integrated agreement.",
        "Memory Aid": "The Zipper Clause: It \"zips up\" the agreement, explicitly stating it is complete and locking out all outside consistent terms.",
        "Cases": "Case 1: Sierra Diesel Injection Service, Inc. v. Burroughs Corp. - A merger clause is strong evidence of integration but can be challenged if the contract doesn't reflect the true commercial reality.\n\nCase 2: UAM-ICV vs. Signal Plastics - A clearly drafted merger clause legally precludes the introduction of any prior side agreements."
    },
    {
        "Rule Name": "Ambiguous Terms",
        "Definition": "Can be explained or supplemented by course of performance, course of dealing, or usage of trade. The hierarchy of control is Express Terms > Course of Performance > Course of Dealing > Usage of Trade. Industry standard can change.",
        "Memory Aid": "Hierarchy Acronym E-P-D-U (Express > course of Performance > course of Dealing > Usage of trade).",
        "Cases": "Case 1: Frigaliment Importing Co. v. B.N.S. International Sales Corp. - When the term \"chicken\" was ambiguous, the court used usage of trade to determine its contractual meaning.\n\nCase 2: Nanakuli Paving & Rock Co. v. Shell Oil Co. - Course of performance and trade usage proved that \"price protection\" was an implied term in the asphalt industry."
    },
    {
        "Rule Name": "UCC § 2-207 Basics",
        "Definition": "A definite and seasonable expression of acceptance operates as an acceptance even if it states terms additional to or different from those offered.",
        "Memory Aid": "The Definite Expression Principle: A form sent as acceptance operates as acceptance, even if it sneaks in extra terms.",
        "Cases": "Case 1: Dorton v. Collins & Aikman Corp. - Forms an enforceable contract despite the offeree's acknowledgment form containing terms not found in the original offer.\n\nCase 2: Itoh & Co. v. Jordan International Co. - Established that exchanging pre-printed forms with clashing terms still creates a contract under the UCC."
    },
    {
        "Rule Name": "Additional Terms",
        "Definition": "Between merchants, additional terms become part of the contract unless the offer limits acceptance, the terms materially alter the contract, or the offeror objects to the change. Otherwise, they become proposals for non-merchants.",
        "Memory Aid": "The Merchant Materiality Test: New terms automatically join the contract between merchants unless they materially alter the deal.",
        "Cases": "Case 1: Step-Saver Data Systems, Inc. v. Wyse Technology - A warranty disclaimer added to the software box materially altered the deal and was excluded.\n\nCase 2: Union Carbide Corp. v. Oscar Mayer Foods Corp. - A new indemnity clause on the back of an invoice was deemed a material alteration and rejected."
    },
    {
        "Rule Name": "Knock-Out Rule",
        "Definition": "Conflicting terms in buyers' and sellers' documents in dispute get knocked out and UCC gap fillers govern.",
        "Memory Aid": "Mutual Destruction: Conflicting clauses annihilate each other, leaving blank space for UCC gap fillers to take over.",
        "Cases": "Case 1: Daitom, Inc. v. Pennwalt Corp. - When buyer and seller forms have conflicting warranty terms, both are knocked out and replaced by UCC gap fillers.\n\nCase 2: Northrop Corp. v. Litronic Industries - Conflicting delivery timelines in forms knocked each other out, defaulting to a \"reasonable time\" gap filler."
    },
    {
        "Rule Name": "Conditional Acceptance",
        "Definition": "Operates as a counteroffer if acceptance is expressly made conditional on assent to the additional or different terms.",
        "Memory Aid": "The Mirror Image Reincarnation: Adding \"expressly conditional\" turns a § 2-207 acceptance back into a traditional counteroffer.",
        "Cases": "Case 1: C. Itoh & Co. v. Jordan Int'l Co. - An acceptance explicitly made conditional on assent to new terms legally operates as a counteroffer.\n\nCase 2: Diamond Fruit Growers, Inc. v. Krack Corp. - If a conditional acceptance is sent, a contract is only formed if the original offeror actively assents to the new conditions."
    },
    {
        "Rule Name": "Non-Conforming Goods as Acceptance",
        "Definition": "A shipment of non-conforming goods counts as an acceptance of the buyer's offer, and simultaneously a breach, unless the seller specifically indicates that the shipment is offered merely as an accommodation.",
        "Memory Aid": "The Breach-by-Box Paradox: Shipping the wrong item binds you to the contract and instantly breaches it.",
        "Cases": "Case 1: Ranger Steel Services, LP v. M/V Cassiopeia - Shipping non-conforming steel without explanation served simultaneously as acceptance of the order and a breach.\n\nCase 2: Corinthian Pharmaceutical Systems, Inc. v. Lederle Laboratories - Explains the baseline rule before analyzing the accommodation exception."
    },
    {
        "Rule Name": "Accommodation",
        "Definition": "An accommodation shipment is a counteroffer that is denied.",
        "Memory Aid": "The \"Hope this Helps\" Exception: Non-conforming goods plus an explanatory note transforms the shipment from a breach into a proposal.",
        "Cases": "Case 1: Baker v. Compton - Sending a slightly different replacement part as an accommodation does not equal a breach if the seller clearly communicates the intent.\n\nCase 2: Corinthian Pharmaceutical Systems, Inc. v. Lederle Laboratories - A partial shipment sent at a different price with a cover letter was a valid accommodation and counteroffer."
    },
    {
        "Rule Name": "Express Warranty",
        "Definition": "Explicitly created through promises, descriptions, samples, or models that are a basis of the bargain. Mere puffery (opinion) does not create a warranty. Ads.",
        "Memory Aid": "Acronym SPAM (Samples, Promises, Affirmations, Models) create warranties; mere puffery does not.",
        "Cases": "Case 1: Hawkins v. McGee - A doctor's explicit promise of a \"100% good hand\" constituted an enforceable express warranty.\n\nCase 2: Daughtrey v. Ashe - An appraisal explicitly describing diamond quality formed an express warranty because it became a basis of the bargain."
    },
    {
        "Rule Name": "Implied Warranty of Merchantability",
        "Definition": "Arises automatically in every sale where the seller is a merchant with respect to goods of a kind. Promises that goods are for ordinary purpose. One-off sales by non-merchants do not count.",
        "Memory Aid": "The Ordinary Purpose Presumption: A merchant automatically promises a toaster will actually toast.",
        "Cases": "Case 1: Webster v. Blue Ship Tea Room, Inc. - A fish bone found in authentic New England chowder did not breach the warranty because it is fit for its ordinary, regional purpose.\n\nCase 2: Shaffer v. Victoria Station, Inc. - A wine glass that shatters in a patron's hand breaches the implied warranty of merchantability."
    },
    {
        "Rule Name": "Implied Warranty of Fitness for a Particular Purpose",
        "Definition": "Arises when the seller knows the buyer is purchasing for a particular purpose distinct from ordinary use. Requires the seller knows the buyer is relying on the seller's expertise.",
        "Memory Aid": "Acronym K-R-Y (seller Knows the purpose, buyer Relies on expertise, seller yields a specific recommendation).",
        "Cases": "Case 1: Catania v. Brown - A buyer who specifically relied on a hardware store owner's recommendation for house paint received this warranty.\n\nCase 2: Lewis v. Mobil Oil Corp. - Supplying the incorrect oil for a specific, known sawmill hydraulic system breached the warranty of fitness."
    },
    {
        "Rule Name": "Disclaimers",
        "Definition": "can apply to Implied Warranties, but they cannot disclaim Express Warranties. To be valid, font size, placement, and color text all matter for conspicuousness.",
        "Memory Aid": "The Neon Sign Requirement: Implied warranties can be waived, but only if the text is physically conspicuous (e.g., bold, contrasting colors).",
        "Cases": "Case 1: Henningsen v. Bloomfield Motors, Inc. - An obscurely printed disclaimer of warranty on a new car was deemed legally unconscionable.\n\nCase 2: Cate v. Dover Corp. - A disclaimer must be physically conspicuous (e.g., bold, large font) to successfully waive implied warranties."
    },
    {
        "Rule Name": "Free on Board (FOB)",
        "Definition": "Establishes exactly when ownership, transport costs, and risk of loss transfer from a seller to a buyer.",
        "Memory Aid": "Freight Off-loading Boundary: The exact three-letter acronym that draws the line where ownership and transit risk transfer.",
        "Cases": "Case 1: A.M. Knitwear Corp. v. All America Export-Import Corp. - Clarifies that the FOB term acts as the precise threshold for shifting liability.\n\nCase 2: National Heater Co., Inc. v. Corrigan Co. Mechanical Contractors, Inc. - Highlights how FOB clauses allocate risk during transit disputes."
    },
    {
        "Rule Name": "FOB Shipping Point",
        "Definition": "Responsibilities transfer to the buyer the moment the goods leave the seller's facility.",
        "Memory Aid": "The Dock Drop: Risk transfers to the buyer the moment the goods leave the seller's facility and enter the truck.",
        "Cases": "Case 1: Eberhard Mfg. Co. v. Brown - Established that in a shipping point contract, the buyer assumes the risk of loss the moment the carrier takes possession.\n\nCase 2: Pestana v. Karinol Corp. - If a contract is silent on destination, the default assumption is a shipping point contract."
    },
    {
        "Rule Name": "FOB Destination",
        "Definition": "The seller retains all risk and costs until the cargo safely reaches the buyer's specified location.",
        "Memory Aid": "The Doorstep Delivery: The seller holds all liability until the cargo crosses the threshold of the buyer's requested location.",
        "Cases": "Case 1: Hales v. Monroe - The seller retained the risk of loss because the goods had not yet physically arrived at the FOB destination.\n\nCase 2: In re Dailey - Title and risk do not pass under an FOB destination contract until the carrier tenders the goods to the buyer's location."
    },
    {
        "Rule Name": "Common Carrier",
        "Definition": "Liability transfers to the buyer immediately.",
        "Memory Aid": "The FedEx Handoff: Giving the goods to a neutral third-party transit company immediately shifts the liability to the buyer.",
        "Cases": "Case 1: Cook Specialty Co. v. Schrlock - Proper tender of goods to a valid common carrier successfully shifts the risk of loss to the buyer.\n\nCase 2: Rheinberg-Kellerei GmbH v. Vineyard Wine Co. - If the seller fails to properly notify the buyer that goods are with the carrier, the risk remains with the seller."
    },
    {
        "Rule Name": "Non-Common Carrier",
        "Definition": "Liability only transfers to the buyer when they receive it from a merchant. If the seller is a non-merchant, risk passes as soon as they tender delivery.",
        "Memory Aid": "Merchant Holds, Layman Folds: Merchants retain risk until physical receipt; non-merchants drop the risk at tender.",
        "Cases": "Case 1: Jason's Foods, Inc. v. Peter Eckrich & Sons, Inc. - When a non-carrier bailee holds the goods, risk transfers based on acknowledgment.\n\nCase 2: Martin v. Melland's Inc. - For a non-merchant seller, simply tendering delivery (making it available) passes the risk to the buyer."
    },
    {
        "Rule Name": "Casualty to Identified Goods",
        "Definition": "Under UCC §2-613, a seller may be excused if goods identified at the time of contracting are damaged or destroyed without fault before the risk of loss passes. If the loss is total, the contract is completely avoided. If partial, the buyer can either avoid the contract or accept the goods with a price discount.",
        "Memory Aid": "The Meteorite Rule: If an act of God destroys the specifically identified goods before risk passes, the contract is completely avoided.",
        "Cases": "Case 1: Valley Forge Flag Co. v. New York - A seller is completely excused from performance if uniquely identified goods are destroyed without fault.\n\nCase 2: Carlson v. Nelson - If the identified goods are only partially damaged, the buyer has the option to take them at a discounted rate."
    },
    {
        "Rule Name": "Excuse by Failure of Presupposed Conditions",
        "Definition": "A seller is excused from delay or non-delivery if performance is made impracticable by an unforeseen contingency that was a basic assumption of the contract. A seller claiming excuse must notify the buyer of the delay or non-delivery.",
        "Memory Aid": "The Foundation Collapse: Performance is excused when an utterly unforeseeable contingency destroys the basic assumption of the contract (impracticability).",
        "Cases": "Case 1: Taylor v. Caldwell - The landmark case where the destruction of a music hall by fire excused the performance of renting it out.\n\nCase 2: Transatlantic Financing Corp. v. United States - The closure of the Suez Canal was not unforeseen or severe enough to legally excuse performance due to impracticability."
    },
    {
        "Rule Name": "Price Fluctuations",
        "Definition": "Increased costs alone do not excuse performance unless the unforeseen contingency completely alters the essential nature of the performance.",
        "Memory Aid": "The Bad Math Doctrine: Market spikes are an assumed commercial risk, not an unforeseeable contingency.",
        "Cases": "Case 1: Missouri Public Service Co. v. Peabody Coal Co. - A massive market increase in the cost of coal did not legally excuse the seller's duty to supply it.\n\nCase 2: Iowa Electric Light & Power Co. v. Atlas Corp. - Uranium price spikes were considered a standard business risk, not a legally excusable contingency."
    },
    {
        "Rule Name": "Force Majeure Clauses",
        "Definition": "Commercial parties frequently supersede UCC default rules by drafting customized clauses to explicitly define what constitutes an excusable event.",
        "Memory Aid": "The Escape Hatch Paragraph: Explicitly drafted commercial clauses that supersede UCC defaults to define what exact events excuse performance.",
        "Cases": "Case 1: PPG Industries, Inc. v. Shell Oil Co. - An explosion at a refinery explicitly triggered the negotiated force majeure clause, excusing performance.\n\nCase 2: Kel Kim Corp. v. Central Markets, Inc. - The inability to procure insurance was not covered by the drafted force majeure clause, meaning performance was not excused."
    },
    {
        "Rule Name": "Right to Cure",
        "Definition": "A seller's right to fix a non-conforming delivery and avoid breach. If the contract deadline has not yet passed, the seller has an absolute right to cure the defect before the deadline expires. If the deadline has passed, the seller is granted a \"further reasonable time\" to cure only if they seasonably notify the buyer and had reasonable grounds to believe their initial non-conforming tender would be acceptable (e.g., sending a newer model, or being unaware of a hidden defect).",
        "Memory Aid": "The Second Chance Provision: The absolute right to swap out non-conforming goods before the contract deadline expires.",
        "Cases": "Case 1: T.W. Oil, Inc. v. Consolidated Edison Co. - A seller was granted additional time to cure a defect because they reasonably believed the initial oil shipment would be acceptable.\n\nCase 2: Zabriskie Chevrolet, Inc. v. Smith - Attempting to cure a brand-new car's defective transmission with a rebuilt one was deemed an insufficient cure."
    },
    {
        "Rule Name": "Shaken Faith Doctrine",
        "Definition": "some defects are so sever that they destroy the buyer's faith in the product and simply cannot be cured.",
        "Memory Aid": "The Lemon Law Emotion: When a defect is so severe that it destroys consumer trust, the seller loses the right to cure.",
        "Cases": "Case 1: Asciolla v. Manter Oldsmobile-Pontiac, Inc. - Severe, fundamental defects in a new vehicle completely destroyed the buyer's confidence, nullifying the seller's right to cure.\n\nCase 2: Rester v. Morrow - A persistent history of breakdowns justified the buyer's rejection of a cure under the shaken faith principle."
    },
    {
        "Rule Name": "Perfect Tender Rule",
        "Definition": "If the goods or the tender of delivery fails in any respect to conform to the contract, the buyer may reject the whole, accept the whole, or accept any commercial units and reject the rest. (Does not apply to Installment Contracts)",
        "Memory Aid": "The 100% or 0% Standard: For a single delivery of goods, \"close enough\" is a breach; it must be completely conforming.",
        "Cases": "Case 1: Ramirez v. Autosport - A buyer has the absolute right to reject a camper for even minor, curable defects under the strict perfect tender rule.\n\nCase 2: Moulton Cavity & Mold, Inc. v. Lyn-Flex Industries, Inc. - Reinforces that the UCC perfect tender standard requires exact conformity, unlike the common law substantial performance rule."
    },
    {
        "Rule Name": "Acceptance of Goods",
        "Definition": "Legally occurs when the buyer signifies the goods are conforming, fails to effectively reject them after a reasonable opportunity to inspect, or acts inconsistently with the seller's ownership.",
        "Memory Aid": "Keep, Use, or Snooze: You accept by signifying approval, acting like the owner, or waiting too long to inspect.",
        "Cases": "Case 1: Waddell v. L.V.R.V. Inc. - Continuing to use an RV for months after purchase legally signified acceptance of the goods.\n\nCase 2: In re Fran Char Press, Inc. - Printing over posters and attempting to salvage them constituted acting inconsistently with the seller's ownership, meaning acceptance occurred."
    },
    {
        "Rule Name": "Rejection of Goods",
        "Definition": "Must be made within a reasonable time after delivery or tender and requires seasonable notification to the seller. Crucially, a buyer must have a reasonable opportunity to inspect the goods before a rejection is valid.",
        "Memory Aid": "The Rapid Return Requirement: Rejection requires seasonable notification and occurs only after a reasonable opportunity to inspect.",
        "Cases": "Case 1: Miron v. Yonkers Raceway, Inc. - Failing to inspect a racehorse immediately upon delivery waived the buyer's right to legally reject it.\n\nCase 2: Gappelberg v. Landrum - A valid rejection requires the buyer to seasonably and unequivocally notify the seller."
    },
    {
        "Rule Name": "Revocation of Acceptance",
        "Definition": "A buyer may revoke acceptance of nonconforming goods if the nonconformity substantially impairs its value to the buyer, provided the goods were accepted on the reasonable assumption the defect would be cured, or if the defect was difficult to discover.",
        "Memory Aid": "The Hidden Flaw Rollback: You can un-accept goods if a substantial impairment was hidden or you assumed it would be cured.",
        "Cases": "Case 1: Jorgensen v. Pressnall - Leaks and defects in a mobile home substantially impaired its value, allowing the buyer to successfully revoke acceptance.\n\nCase 2: McCullough v. Bill Swad Chrysler-Plymouth, Inc. - Continued use of a vehicle after revoking acceptance did not waive the revocation because the use was deemed reasonable under the circumstances."
    },
    {
        "Rule Name": "Anticipatory Repudiation & Adequate Assurance",
        "Definition": "When a party clearly indicates an intention not to perform, the aggrieved party may suspend their own performance. If reasonable grounds for insecurity arise, a party may demand in a record adequate assurance of due performance; failure to provide assurance within a reasonable time (not exceeding 30 days) operates as a repudiation.",
        "Memory Aid": "The 30-Day Show Me Rule: If a party indicates they won't perform, you can demand written proof; failure to provide it within 30 days equals repudiation.",
        "Cases": "Case 1: Hochster v. De La Tour - Established the rule that if a party clearly repudiates ahead of time, the other party can sue immediately.\n\nCase 2: AMF, Inc. v. McDonald's Corp. - A buyer's failure to provide demanded written assurances regarding cash register software operated as a full repudiation."
    },
    {
        "Rule Name": "Direct Damages",
        "Definition": "These cover the immediate loss in value of the breaching party's performance. Calculated as the difference between what was promised and what was actually received, or the market value of the uncompleted work.",
        "Memory Aid": "The Expectation Gap: Calculating the exact math difference between the promised performance and the received reality.",
        "Cases": "Case 1: Hawkins v. McGee - Measured direct damages as the value difference between the promised \"perfect hand\" and the resulting scarred hand.\n\nCase 2: Sullivan v. O'Connor - The core expectation damages compensate for the immediate loss in value of the failed performance."
    },
    {
        "Rule Name": "Consequential Damages",
        "Definition": "These cover indirect, but foreseeable, losses that occurred as a result of the breach. This typically includes lost profits or missed business opportunities that the breaching party knew or should have known would happen. Only buyers can recover consequential damages under Article 2; sellers cannot.",
        "Memory Aid": "The Domino Effect: Indirect losses (like missed business opportunities) that the breaching party foreseeably knew would topple.",
        "Cases": "Case 1: Hadley v. Baxendale - Established that consequential damages are only recoverable if they were reasonably foreseeable to the breaching party.\n\nCase 2: Spang Industries v. Aetna Casualty - Foreseeable crash and delay costs in bridge construction were awarded as consequential damages."
    },
    {
        "Rule Name": "Seller's Action for the Price",
        "Definition": "An extraordinary remedy allowing the seller to recover the full contract price. It is strictly limited to cases where the buyer accepted the goods, the goods were lost or damaged after risk of loss passed to the buyer, or the goods are identified to the contract and cannot reasonably be resold.",
        "Memory Aid": "The Forced Sale Remedy: The extraordinary right to demand the full contract price if the custom goods are completely unsellable to anyone else.",
        "Cases": "Case 1: Foxco Industries, Ltd. v. Fabric World, Inc. - A seller successfully recovered the full contract price for specially manufactured fabric that had no alternative market.\n\nCase 2: N. Dorman & Co. v. Noon Hour Food Products - The seller won an action for the price because the buyer had already legally accepted the perishable goods."
    },
    {
        "Rule Name": "Seller's Resale Damages",
        "Definition": "A seller may resell goods in good faith and in a commercially reasonable manner and recover the difference between the contract price and the resale price, plus incidental damages.",
        "Memory Aid": "The Good Faith Gap: Sell the goods elsewhere in a commercially reasonable manner, and sue the original buyer for the deficit.",
        "Cases": "Case 1: Apex Oil Co. v. Belcher Co. of New York - A seller's resale of fuel must strictly adhere to commercially reasonable standards to recover the price difference.\n\nCase 2: Afram Export Corp. v. Metallurgiki Halyps, S.A. - Demonstrated a seller recovering the exact difference between the breached contract price and the subsequent scrap resale price."
    },
    {
        "Rule Name": "Lost Profits",
        "Definition": "often too speculative to calculate",
        "Memory Aid": "The Statistical Certainty Hurdle: Damages cannot be a speculative guess; they must be calculable based on solid business data.",
        "Cases": "Case 1: Fera v. Village Plaza, Inc. - Even a new business can recover lost profits if they provide enough statistical evidence to calculate them with reasonable certainty.\n\nCase 2: Kenford Co. v. County of Erie - The court denied lost profit claims for an unbuilt domed stadium because the projections were entirely too speculative."
    },
    {
        "Rule Name": "Lost Volume Seller",
        "Definition": "If the standard market measure of damages is inadequate to put the seller in as good a position as performance would have, the seller can recover the lost profit (including reasonable overhead) they would have made from full performance.",
        "Memory Aid": "The Infinite Inventory Concept: If the seller had enough supply to sell to both the breaching and substitute buyer, they recover the lost profit of the breached sale.",
        "Cases": "Case 1: Neri v. Retail Marine Corp. - A boat dealer who possessed ample inventory recovered the exact lost profit from the breached sale, as reselling the boat didn't make them whole.\n\nCase 2: R.E. Davis Chemical Corp. v. Diasonics, Inc. - Medical equipment manufacturers must explicitly prove they had the capacity to produce and sell additional units to claim lost volume status."
    },
    {
        "Rule Name": "Buyer's Cover Damages",
        "Definition": "A buyer may make, in good faith and without unreasonable delay, any reasonable purchase of substitute goods, recovering the difference between the cost of cover and the contract price.",
        "Memory Aid": "The Substitute Shopper Rule: The buyer makes a good-faith purchase of replacement goods and recovers the markup cost.",
        "Cases": "Case 1: Laredo Hides Co., Inc. v. H&H Meat Products Co. - A buyer acted reasonably by immediately buying substitute cowhides on the open market and recovering the price difference.\n\nCase 2: Huntington Beach Union High School Dist. v. Continental Information Systems Corp. - The school district was entitled to cover damages after the seller failed to deliver the promised computers on time."
    },
    {
        "Rule Name": "Mitigation of Damages",
        "Definition": "A non-breaching party has a legal obligation to use reasonable efforts to avoid or minimize damages. Failure to mitigate defeats a claim for consequential damages (but not expectation damages).",
        "Memory Aid": "The Stop the Bleeding Duty: A non-breaching party must take legally reasonable steps to minimize their own financial losses.",
        "Cases": "Case 1: Rockingham County v. Luten Bridge Co. - A construction company failed to mitigate damages by continuing to build a bridge after being notified of the contract breach.\n\nCase 2: Shirley MacLaine Parker v. Twentieth Century-Fox Film Corp. - An injured party is not required to accept an inferior or substantially different substitute to mitigate damages."
    },
    {
        "Rule Name": "Incidental Damages",
        "Definition": "These cover commercially reasonable expenses incurred by the non-breaching party as a direct result of the breach (e.g., costs of inspecting, transporting, storing, or returning rightfully rejected goods).",
        "Memory Aid": "The Out-of-Pocket Extras: Commercially reasonable expenses incurred explicitly for inspecting, transporting, or storing rightfully rejected goods.",
        "Cases": "Case 1: Petroleo Brasileiro, S.A. v. Ameropan Oil Corp. - Banking fees and extra storage costs directly resulting from a breach are recoverable incidental damages.\n\nCase 2: S&R Metals, Inc. v. C. Itoh & Co. - The non-breaching party recovered the specific costs associated with inspecting and holding the rejected steel."
    },
    {
        "Rule Name": "Statute of Limitations",
        "Definition": "a plaintiff has exactly four years to commence an action for breach of a sales contract. This four-year clock starts ticking when the cause of action accrues, whether or not the plaintiff is aware of it. Therefore, if a good contains a hidden defect that does not manifest until more than four years after the sale, the buyer is completely barred from bringing a breach of warranty action.",
        "Memory Aid": "The Four-Year Fuse: The absolute deadline clock starts ticking upon tender of delivery, regardless of whether a hidden defect is discovered later.",
        "Cases": "Case 1: Standard Alliance Industries, Inc. v. Black Clawson Co. - Enforces the strict four-year UCC statute of limitations starting from the date of tender of delivery.\n\nCase 2: Safeway Stores, Inc. v. Certainteed Corp. - Clarifies that the standard \"discovery rule\" does not normally delay the UCC 4-year clock for hidden defects unless a future performance warranty exists."
    },
    {
        "Rule Name": "Requirements of Negotiability",
        "Definition": "To be a negotiable instrument, an obligation must be a written, unconditional promise or order to pay a fixed amount of money, payable to bearer or to order, payable on demand or at a definite time, and contain no extraneous non-monetary undertakings.",
        "Memory Aid": "Acronym W-U-P-F-M (Written, Unconditional Promise, Fixed amount of Money, payable on demand/time, to order/bearer).",
        "Cases": "Case 1: Holly Hill Acres, Ltd. v. Charter Bank of Gainesville - A promissory note that explicitly incorporated the complex terms of a separate mortgage lost its negotiability.\n\nCase 2: Triffin v. Dillabough - Standardized money orders properly met all formal requirements to be treated as negotiable instruments."
    },
    {
        "Rule Name": "Instrument Conditions",
        "Definition": "Extraneous conditions destroy negotiability because they are performer-specific.",
        "Memory Aid": "The No Strings Attached Mandate: Adding extraneous, performer-specific requirements destroys negotiability and turns it into a normal contract.",
        "Cases": "Case 1: DBA Enterprises, Inc. v. Findlay - Adding conditional promises (like requiring specific performance) destroys the negotiability of the instrument.\n\nCase 2: In re Boardwalk Marketplace Securities Litigation - Notes that were explicitly made subject to external, unattached agreements were ruled non-negotiable."
    },
    {
        "Rule Name": "Representative Signatures",
        "Definition": "Watch out for representative signatures (e.g., \"A as Co. Pres.\") regarding exactly who holds personal liability for the instrument.",
        "Memory Aid": "Title or Trouble: If you sign for a company without listing your corporate title, you take on personal liability.",
        "Cases": "Case 1: Nichols v. Seale - An agent who signs a corporate note without explicitly indicating their representative capacity becomes personally liable for the debt.\n\nCase 2: Mundaca Investment Corp. v. Rivera - A signature clearly indicating the signer is acting as a corporate president successfully shields them from personal liability."
    },
    {
        "Rule Name": "Holder in Due Course (HIDC)",
        "Definition": "A holder who takes an instrument utilizing the VEgAN elements: for Value, in Good faith, and Absence of Notice that it is overdue, dishonored, altered, forged, or subject to a third-party claim or defense.",
        "Memory Aid": "Acronym VEgAN (Value, in Good faith, and Absence of Notice regarding defects).",
        "Cases": "Case 1: Any Kind Checks Cashed, Inc. v. Talcott - A check-cashing business failed the objective good faith test and thus failed to qualify as an HIDC.\n\nCase 2: State Bank of Brooten v. American National Bank - To be an HIDC, the purchaser must take the instrument with zero notice that it has been dishonored or defaulted upon."
    },
    {
        "Rule Name": "Value vs. Consideration",
        "Definition": "Value is not the same as consideration. A promise to do something in the future has no \"value\" for an HIDC until that future promise actually vests or happens.",
        "Memory Aid": "Cash vs. IOU: Consideration is just making a promise; Value is only achieved when the promise actually vests or happens.",
        "Cases": "Case 1: Carter & Grimsley v. Omni Trading, Inc. - An unperformed promise to provide legal services in the future does not constitute \"value\" for HIDC status.\n\nCase 2: Korzenik v. Supreme Radio, Inc. - HIDC status is only granted to the exact extent that the agreed-upon value has actually been executed."
    },
    {
        "Rule Name": "HIDC Protections & Real Defenses",
        "Definition": "An HIDC takes the instrument free of standard personal contract defenses, but remains subject to \"real defenses\" (infancy, duress, lack of legal capacity, illegality rendering the obligation void, and discharge in insolvency proceedings).",
        "Memory Aid": "The Teflon Shield: Repels personal contract defenses but can still be pierced by real defenses (like infancy or insolvency).",
        "Cases": "Case 1: Seinfeld v. Commercial Bank & Trust Co. - An HIDC successfully takes the instrument completely free of standard personal defenses, such as failure of consideration.\n\nCase 2: Federal Deposit Ins. Corp. v. Culver - Fraud in the factum (tricking someone into signing a note they thought was a receipt) is a \"real defense\" that defeats an HIDC."
    },
    {
        "Rule Name": "HIDC vs. Fraud",
        "Definition": "An HIDC Bona Fide Purchaser (BFP) cuts off liability for fraud committed by the party that sold the HIDC the instrument (e.g., if fake goods were delivered).",
        "Memory Aid": "The Clean Hands Upgrade: An HIDC cuts off liability for fraud in the inducement, punishing the defrauded maker rather than the innocent HIDC purchaser.",
        "Cases": "Case 1: Universal C.I.T. Credit Corp. v. Ingel - An HIDC completely cuts off liability for fraud in the inducement committed by the original seller.\n\nCase 2: Hildner v. Fox - A holder in due course successfully defeated the maker's claim that the underlying goods were fraudulently misrepresented."
    },
    {
        "Rule Name": "Shelter Rule",
        "Definition": "A purchaser of a negotiable instrument who fails to qualify as an HIDC (e.g., received it as a gift) acquires all the enforcement rights of their transferor, including the transferor's HIDC rights.",
        "Memory Aid": "The Umbrella Effect: Taking an instrument from an HIDC covers you with their exact same superpower rights, even if you received it as a gift.",
        "Cases": "Case 1: Canyonville Eighth Street Ltd. v. Bank of America - A non-qualifying transferee legally inherits the powerful enforcement rights of their transferor.\n\nCase 2: Great Western Bank v. Steve James Ford, Inc. - The shelter rule protected a purchaser who knew of a default, solely because they bought it from a valid HIDC."
    },
    {
        "Rule Name": "Secured Transaction",
        "Definition": "A loan or credit arrangement where the borrower pledges personal property (collateral) to secure a debt.",
        "Memory Aid": "The Collateral Hostage: A credit arrangement where the borrower pledges personal property to secure a debt.",
        "Cases": "Case 1: In re Bollinger Corp. - Established the foundational requirements for creating a valid secured transaction using integrated loan documents.\n\nCase 2: Benedict v. Ratner - The historical precursor case outlining the strict necessity for creditors to actually control the collateral in a secured transaction."
    },
    {
        "Rule Name": "Attachment of Security Interest",
        "Definition": "Enforceable against the debtor only when the secured party gives value, the debtor has rights, and the debtor signs a security agreement with description of the collateral.",
        "Memory Aid": "Acronym V-R-S (Value given, debtor has Rights, Signed agreement with a description).",
        "Cases": "Case 1: In re Schwalb - A standard pawn shop ticket possessed all the necessary elements to act as a signed security agreement for attachment.\n\nCase 2: Gibson County Farm Bureau Cooperative Ass’n v. Greer - Attachment fails entirely if the debtor does not actually have legal rights in the collateral being pledged."
    },
    {
        "Rule Name": "Composite Document Rule",
        "Definition": "A separate document explicitly labeled \"security agreement\" is not strictly required; all relevant loan documents may be examined together to determine if a security agreement exists and a security interest was agreed upon.",
        "Memory Aid": "The Puzzle Pieces Doctrine: All relevant loan documents can be examined together to find a valid security agreement.",
        "Cases": "Case 1: In re Numeric Corp. - A formal security agreement isn't required if a financing statement and corporate resolutions collectively prove the intent to attach.\n\nCase 2: In re Amex-Protein Development Corp. - Reading a promissory note and financing statement together successfully satisfied the written agreement requirement."
    },
    {
        "Rule Name": "Perfection vs. Attachment",
        "Definition": "If you have a proper security agreement but fail to perfect it (e.g., by not filing public notice), the unperfected agreement is still a valid traditional breach of contract remedy against the debtor.",
        "Memory Aid": "Attachment = Me vs. You; Perfection = Me vs. The World: Attachment binds the debtor, but public perfection establishes priority against competing creditors.",
        "Cases": "Case 1: Knox v. Phoenix Leasing Inc. - An unperfected security interest remains fully valid against the defaulting debtor, but will lose priority to perfected creditors.\n\nCase 2: In re Peregrine Entertainment, Ltd. - Perfection of security interests in copyrights requires federal filing, distinguishing it from standard state attachment."
    },
    {
        "Rule Name": "Descriptions",
        "Definition": "Filing notices must describe collateral by specific categories (e.g., \"store shelves\") or use VINs/legal real estate descriptions. Vague terms like \"inventory and real estate\" are legally insufficient.",
        "Memory Aid": "Private Specific, Public Broad: Specific categories (like VINs) are required for the private agreement, but super-generic terms work for the public filing notice.",
        "Cases": "Case 1: In re Grabowski - Super-generic descriptions like \"all assets\" are legally valid in a public financing statement to put others on notice.\n\nCase 2: In re Laminated Veneers Co. - Describing collateral broadly as \"equipment\" in the private security agreement was insufficient to attach specific commercial trucks."
    },
    {
        "Rule Name": "Purchase Money Security Interest (PMSI)",
        "Definition": "A PMSI from a retailer to a consumer (e.g., financing a fridge directly through Best Buy) automatically perfects upon attachment without the need to file.",
        "Memory Aid": "The Store Credit Auto-Lock: Financing a consumer good directly through the retailer perfects automatically upon attachment without a public filing.",
        "Cases": "Case 1: In re Manuel - A PMSI in consumer goods purchased for personal use perfects automatically upon attachment without a public filing.\n\nCase 2: General Electric Capital Commercial Automotive Finance, Inc. v. Spartan Motors, Ltd. - Details the strict rules and super-priority status for a PMSI in business inventory."
    },
    {
        "Rule Name": "Thief/Consignment Rule",
        "Definition": "A thief only possesses goods; they do not have legal title. Therefore, a store owner cannot attach security rights to stolen goods.",
        "Memory Aid": "Nemo dat (Cannot give what you do not have): A thief only possesses physical goods, not legal title, so they cannot attach security rights to them.",
        "Cases": "Case 1: National Pawn Brokers Unlimited v. Osterman, Inc. - A thief possesses absolutely no legal title to goods and therefore cannot grant a valid security interest in them.\n\nCase 2: In re Sitkin Smelting & Refining, Inc. - Differentiates how legal title and security interests operate distinctly in complex consignment arrangements."
    }
]

# --- State Initialization ---
if 'rules_df' not in st.session_state:
    st.session_state.rules_df = pd.DataFrame(default_rules)

# Question Counter ensures the text box completely clears on a new question
if 'q_counter' not in st.session_state:
    st.session_state.q_counter = 0

# --- Setup Tabs ---
tab1, tab2 = st.tabs(["🎯 Flashcards", "✏️ Edit Rules Library"])

# ==================== TAB 2: EDITABLE DICTIONARY ====================
with tab2:
    st.subheader("Modify Your Rules & Definitions Directly")
    st.write("You can change any row below, double-click a box to edit it, or scroll to the bottom to add new entries.")
    
    edited_df = st.data_editor(
        st.session_state.rules_df, 
        num_rows="dynamic", 
        use_container_width=True,
        key="editor_grid"
    )
    
    if st.button("Save Changes & Refresh Deck"):
        st.session_state.rules_df = edited_df
        st.success("Library updated successfully!")
        st.rerun()

# ==================== TAB 1: LAW FLASHCARDS ====================
with tab1:
    
    # Fun Animated Wave Graphic
    st.markdown("""
        <style>
        .wave-container {
            font-size: 35px;
            text-align: center;
            animation: wave-animation 3s infinite linear;
            display: inline-block;
            width: 100%;
            margin-bottom: -15px;
        }
        @keyframes wave-animation {
            0% { transform: translateY(0px); }
            25% { transform: translateY(-5px); }
            50% { transform: translateY(0px); }
            75% { transform: translateY(5px); }
            100% { transform: translateY(0px); }
        }
        </style>
        <div class="wave-container">🌊 🏄‍♂️ 🌊 🏄‍♀️ 🌊 🏄‍♂️ 🌊</div>
    """, unsafe_allow_html=True)
    
    st.markdown("<h1 style='text-align: center; color: #003366;'>DAVE'S LAW</h1>", unsafe_allow_html=True)
    st.markdown("---")

    # Guard check for empty database
    if st.session_state.rules_df.empty:
        st.warning("Your rules library is empty. Go to the 'Edit Rules Library' tab to add or reset rules.")
    else:
        # Build dictionary from the current table to easily query rows by Rule Name
        active_rules = st.session_state.rules_df.set_index("Rule Name").to_dict(orient="index")
        rule_names = list(active_rules.keys())

        # Initialize or fetch a random question
        if 'term' not in st.session_state or st.session_state.term not in active_rules:
            st.session_state.term = random.choice(rule_names)
            st.session_state.ask_term = random.choice([True, False])
            st.session_state.answered = False

        current_def = active_rules[st.session_state.term].get("Definition", "")
        correct_answer = st.session_state.term if st.session_state.ask_term else current_def

        # Render Question Prompt
        if st.session_state.ask_term:
            st.subheader("Identify the Rule Name for this definition:")
            st.info(current_def)
        else:
            st.subheader("Provide the definition for this Rule:")
            st.info(st.session_state.term)

        # Main Input Form
        with st.form("guess_form"):
            # The dynamic key clears the box when the counter changes
            dynamic_key = f"guess_box_{st.session_state.q_counter}"
            guess = st.text_area("Your Guess:", height=100, disabled=st.session_state.answered, key=dynamic_key)
            
            button_label = "Next Question" if st.session_state.answered else "Submit Guess"
            submitted = st.form_submit_button(button_label)

        # Logic Handling
        if submitted:
            if not st.session_state.answered:
                # Lock in the guess and score it
                st.session_state.answered = True
                st.session_state.guess = guess
                st.rerun()
            else:
                # Clear everything out and move to the next question
                st.session_state.q_counter += 1
                st.session_state.term = random.choice(rule_names)
                st.session_state.ask_term = random.choice([True, False])
                st.session_state.answered = False
                st.rerun()

        # Render Scoring and Correct Answer
        if st.session_state.answered:
            # Score Calculation
            guess_words = set(st.session_state.guess.lower().split())
            answer_words = set(correct_answer.lower().split())
            
            if not answer_words:
                score = 100.0
            else:
                score = round((len(guess_words.intersection(answer_words)) / len(answer_words)) * 100.0, 1)
            
            # Simple Correct/Incorrect Threshold (60%)
            if score >= 60.0:
                st.success("## ✅ CORRECT!")
            else:
                st.error("## ❌ INCORRECT")
                
            st.info(f"**Exact Answer:**\n\n{correct_answer}")
            
            # Retrieve supplemental info for the boxes
            memory_aid = active_rules[st.session_state.term].get("Memory Aid", "")
            cases = active_rules[st.session_state.term].get("Cases", "")
            
            # Render new individual boxes if data exists
            if memory_aid:
                st.success(f"**🧠 Memory Aid:**\n\n{memory_aid}")
                
            if cases:
                st.warning(f"**⚖️ Cases:**\n\n{cases}")