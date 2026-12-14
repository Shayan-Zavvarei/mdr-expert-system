# Review status codes

These are the status values in the company's MDR. The meanings and next steps are
inferred from the MDR and are to be confirmed against real comment sheets during
calibration.

| Status           | Meaning (en)                              | معنی (fa)                         | Next step for the document owner                    |
|------------------|-------------------------------------------|-----------------------------------|-----------------------------------------------------|
| APP              | Approved                                  | تأیید شد                          | Proceed; issue the next POI when due                |
| COM              | Commented: approval withheld until comments are addressed | دارای نظر (کامنت‌دار)  | Reply to every comment, revise, resubmit next Rev   |
| REJ              | Rejected                                  | رد شد                             | Rework the design and resubmit                       |
| Stamped as AFC   | Approved and stamped for construction     | مهر «تأیید برای اجرا» خورد         | Final; no further action                             |

Observed flow: Rev 00 IFC → APP → Rev 01 AFD or AFC (same content, client cover) →
Stamped as AFC. <!-- el-002 -->

## Choosing a status (reviewer mode)

- No Major comments and nothing that changes the design → APP.
- Comments that must be addressed, design basically sound → COM.
  Observed: a COM with a few owner-preference comments was answered by a reply sheet
  alone, with the changes carried into the next design phase (no revised document
  in that transmittal). <!-- el-001 -->
- A later revision that follows the previous comments or meeting minutes, and asks
  approval only for decisions it actually settles, was approved with no comments,
  although its deferred items were still open. <!-- st-001 -->
- APP is issued with no comment sheet, only the transmittal. The approved revision
  then comes back stamped AFC with the same revision number. <!-- st-001 -->
- The design is wrong in a way that needs rework, the scope is missing, or earlier
  Major comments were ignored again → REJ.
- A resubmission whose changes are not marked (no revision clouds / delta tags) was
  returned without review by a short letter ("review not possible; apply revision
  marks and resend"), not by a comment sheet. Seen once, on a project whose client had
  made revision marks mandatory by an earlier letter. <!-- st-003 -->
- Do not recommend "Stamped as AFC" from a review: it is the final stamp on an issue
  that is already approved, not a review outcome.

When the real status differs from the recommended one in calibration, record why in
the discipline skill's lessons: status choice is often a matter of the client's
habits (for example, never approving a first submission), and that is exactly what
calibration is for.
