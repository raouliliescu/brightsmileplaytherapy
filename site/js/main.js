(function () {
  "use strict";

  var yearNode = document.getElementById("current-year");
  if (yearNode) {
    yearNode.textContent = String(new Date().getFullYear());
  }

  /* FAQs page: expand/collapse all helper */
  var toggleAllBtn = document.getElementById("toggle-all-faqs");
  var faqItems = document.querySelectorAll(".faq-item");
  if (toggleAllBtn && faqItems.length > 0) {
    toggleAllBtn.hidden = false;

    var updateToggleLabel = function () {
      var allOpen = Array.prototype.every.call(faqItems, function (item) {
        return item.hasAttribute("open");
      });
      var label = toggleAllBtn.querySelector(".button-label");
      if (label) {
        label.textContent = allOpen ? "Collapse all answers" : "Expand all answers";
      }
      toggleAllBtn.setAttribute("aria-expanded", String(allOpen));
    };

    toggleAllBtn.addEventListener("click", function () {
      var allOpen = Array.prototype.every.call(faqItems, function (item) {
        return item.hasAttribute("open");
      });
      Array.prototype.forEach.call(faqItems, function (item) {
        if (allOpen) {
          item.removeAttribute("open");
        } else {
          item.setAttribute("open", "");
        }
      });
      updateToggleLabel();
    });

    Array.prototype.forEach.call(faqItems, function (item) {
      item.addEventListener("toggle", updateToggleLabel);
    });

    updateToggleLabel();
  }

  /* Contact page: progressive-enhancement enquiry summary builder */
  var enquiryForm = document.getElementById("enquiry-builder");
  var enquiryOutput = document.getElementById("enquiry-output");
  var copyBtn = document.getElementById("copy-enquiry-btn");
  var emailBtn = document.getElementById("email-enquiry-btn");
  var copyStatus = document.getElementById("copy-status");

  if (enquiryForm && enquiryOutput) {
    var roleField = document.getElementById("enquirer-role");
    var formatField = document.getElementById("session-format");
    var ageField = document.getElementById("child-age");
    var focusField = document.getElementById("focus-area");
    var notesField = document.getElementById("enquiry-notes");

    var buildSummary = function () {
      var lines = [
        "Enquiry for Jane Doe (Bright Smile Play Therapy)",
        "Enquiring as: " + (roleField ? roleField.value : ""),
        "Preferred format: " + (formatField ? formatField.value : ""),
        "Child's age bracket: " + (ageField ? ageField.value : ""),
        "Main focus: " + (focusField ? focusField.value : "")
      ];
      var notes = notesField ? notesField.value.trim() : "";
      if (notes) {
        lines.push("Notes: " + notes);
      }
      var summary = lines.join("\n");
      enquiryOutput.textContent = summary;

      if (emailBtn) {
        var subject = encodeURIComponent("Play Therapy Enquiry — Bright Smile Play Therapy");
        var body = encodeURIComponent(summary);
        emailBtn.setAttribute("href", "mailto:enquiries@brightsmileplaytherapy.co.uk?subject=" + subject + "&body=" + body);
      }
    };

    enquiryForm.addEventListener("input", buildSummary);
    enquiryForm.addEventListener("change", buildSummary);
    buildSummary();

    if (copyBtn && copyStatus) {
      copyBtn.addEventListener("click", function () {
        var text = enquiryOutput.textContent || "";
        if (!text) {
          return;
        }
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(
            function () {
              copyStatus.textContent = "Enquiry summary copied to clipboard.";
            },
            function () {
              copyStatus.textContent = "Please select and copy the summary above.";
            }
          );
        } else {
          copyStatus.textContent = "Please select and copy the summary above.";
        }
      });
    }
  }
})();
