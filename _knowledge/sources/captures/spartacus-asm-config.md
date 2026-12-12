committed 2026-12-07 (fetch time not recorded; the date is the file's first commit) The URL is pinned to commit c89f164a, so the bytes behind it cannot change, and no fetch date is claimed for a re-fetch nobody ran.

[1] default-occ-asm-config.ts — raw.githubusercontent.com
https://raw.githubusercontent.com/SAP/spartacus/c89f164a/feature-libs/asm/occ/adapters/default-occ-asm-config.ts

/*
 * SPDX-FileCopyrightText: 2026 SAP Spartacus team <spartacus-team@sap.com>
 *
 * SPDX-License-Identifier: Apache-2.0
 */

import { OccConfig } from '@spartacus/core';

export const defaultOccAsmConfig: OccConfig = {
 backend: {
 occ: {
 endpoints: {
 asmCustomerSearch: '/assistedservicewebservices/customers/search',
 asmCustomerLists: '/assistedservicewebservices/customerlists',
 asmBindCart: '/assistedservicewebservices/bind-cart',
 asmCreateCustomer: '/assistedservicewebservices/customers',
 asmSessionEvent:
 'assistedservicewebservices/${baseSiteId}/users/${userId}/asmSessionEvents',
 },
 },
 },
};
