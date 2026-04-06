# Solution

**Brief Description**: Using regulatory databases to find information about a business

---

Performing a reverse-image search on the image should lead you to Astralis' website, who use the business name "Astralia Instrumentation Consortium".

If you web search "Organisational representative", it should lead you to [this page](https://www.asic.gov.au/for-business-and-companies/business-names/representatives-of-business-name-holders/organisation-representative/) on ASIC's website. The title of this challenge is a reference to ASIC, with the capital "B" being a red-herring for the BASIC programming language.

The website explains that the name of orgnaisational representatives are published on the "business names register". The page references ASIC Connect at the end.

This will hopefully lead to the [ASIC Connect](https://connectonline.asic.gov.au/RegistrySearch/) website. You need to click the "Search business names register" tab at the top (you won't see the organisational representative for Astralia otherwise), and search within "Business names index" (again doing anything else won't get the right result). 

There are 4 results for "Astralia Instrumentation Consortium", clicking the one with a status of "Registered" lets you see there are 2 organisational representatives: a person and a company. The company, `U@MQ LTD` (Macquarie University), is the flag.